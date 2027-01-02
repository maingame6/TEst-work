#!/usr/bin/env python3
"""Losslessly rotate CRYPTEX specialist and shadow decision journals.

Keep each writer\'s full replay/deduplication cache in its active CSV. Archives,
manifests and active tails are committed together in an isolated checkout.
Never touch paper wallets, order fills, equity, or recorded candle timestamps.
"""
import argparse
import csv
import gzip
import hashlib
import itertools
import json
import os
import pathlib
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone

SOURCE = 'subagent_decisions.csv'
MANIFEST = 'subagent_decisions_archive_manifest.json'
ARCHIVE_DIR = 'subagent_decisions_archive'
MAX_ACTIVE_BYTES = 24 * 1024 * 1024
KEEP_ROWS = 128
EXPECTED_COLUMNS = ('utc', 'candle_ts', 'parent', 'decision', 'symbol',
                    'baseline_signal', 'baseline_symbol', 'exploratory',
                    'outcome', 'review_note', 'vote_details', 'support',
                    'opposition', 'neutral', 'veto_count', 'factor_score',
                    'subagents', 'paper_only')

MAX_GIT_BLOB_BYTES = 96 * 1024 * 1024
SHADOW_COLUMNS = ('utc', 'model', 'action', 'symbol', 'reason', 'score', 'paper')
SHADOW_KEEP_ROWS = 512  # shadow_state.json caches up to 400 decisions

@dataclass(frozen=True)
class Journal:
    source: str
    manifest: str
    archive_dir: str
    columns: tuple
    keep_rows: int
    min_tail: int

SPECIALIST = Journal(SOURCE, MANIFEST, ARCHIVE_DIR, EXPECTED_COLUMNS, KEEP_ROWS, 40)
SHADOW = Journal('shadow_decisions.csv', 'shadow_decisions_archive_manifest.json',
                 'shadow_decisions_archive', SHADOW_COLUMNS, SHADOW_KEEP_ROWS, 400)


def _sha256_file(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def _safe_rows(reader):
    for row in reader:
        if None in row or any(value is None for value in row.values()):
            raise ValueError('Corrupt decision CSV: missing or extra columns')
        yield row


def _open_csv(path, journal):
    stream = path.open('r', encoding='utf-8', newline='')
    reader = csv.DictReader(stream, strict=True)
    if tuple(reader.fieldnames or ()) != journal.columns:
        stream.close()
        raise ValueError(f'Unexpected {journal.source} CSV schema; refuse rotation')
    return stream, reader


def _new_temp(parent, suffix):
    fd, path = tempfile.mkstemp(prefix='.cryptex-rotation-', suffix=suffix,
                                 dir=parent)
    os.close(fd)
    return pathlib.Path(path)


def _count(path, journal):
    stream, reader = _open_csv(path, journal)
    try:
        return sum(1 for _ in _safe_rows(reader))
    finally:
        stream.close()


def verify(data_dir, *, journal=SPECIALIST):
    data_dir = pathlib.Path(data_dir)
    path = data_dir / journal.manifest
    archive_dir = data_dir / journal.archive_dir
    if path.is_symlink() or archive_dir.is_symlink():
        raise ValueError('Journal archive paths must not be symbolic links')
    if not path.exists():
        if archive_dir.exists() and any(archive_dir.glob('*.csv.gz')):
            raise ValueError('Journal archives exist without a manifest')
        return {'archives': 0, 'archived_rows': 0}
    info = json.loads(path.read_text(encoding='utf-8'))
    if info.get('version') != 1 or not isinstance(info.get('archives'), list):
        raise ValueError('Unrecognised decision archive manifest')
    total = 0
    names = set()
    for item in info['archives']:
        name = item['file']
        if (pathlib.Path(name).name != name or '/' in name or '\\' in name
                or not name.endswith('.csv.gz') or name in names):
            raise ValueError('Unsafe archive path')
        names.add(name)
        archive = archive_dir / name
        if archive.is_symlink() or not archive.is_file() or _sha256_file(archive) != item['sha256_gzip']:
            raise ValueError('Missing or altered decision archive: ' + name)
        with gzip.open(archive, 'rt', encoding='utf-8', newline='') as stream:
            reader = csv.DictReader(stream, strict=True)
            if tuple(reader.fieldnames or ()) != journal.columns:
                raise ValueError('Wrong archived decision schema')
            n = sum(1 for _ in _safe_rows(reader))
        if type(item['rows']) is not int or n != item['rows'] or n <= 0:
            raise ValueError('Archive row count mismatch: ' + name)
        total += n
    if type(info['archived_rows']) is not int or total != info['archived_rows']:
        raise ValueError('Total archive row count mismatch')
    if names != {p.name for p in archive_dir.glob('*.csv.gz')}:
        raise ValueError('Unmanifested journal archive files')
    return {'archives': len(info['archives']), 'archived_rows': total}


def rotate(data_dir, *, max_bytes=MAX_ACTIVE_BYTES, keep_rows=None, journal=SPECIALIST):
    data_dir = pathlib.Path(data_dir)
    source = data_dir / journal.source
    keep_rows = journal.keep_rows if keep_rows is None else keep_rows
    if source.is_symlink() or not source.is_file():
        raise FileNotFoundError(f'Refusing to invent missing {journal.source} log')
    if keep_rows < journal.min_tail or max_bytes < 1:
        raise ValueError(f'Keep at least the {journal.min_tail} cached decisions for {journal.source}')
    if source.stat().st_size < min(max_bytes, MAX_GIT_BLOB_BYTES):
        return {'status': 'OK_NO_ROTATION', 'active_bytes': source.stat().st_size}
    verify(data_dir, journal=journal)
    manifest_path = data_dir / journal.manifest
    manifest = (json.loads(manifest_path.read_text(encoding='utf-8'))
                if manifest_path.exists() else {'version': 1, 'archives': [],
                                                'archived_rows': 0})
    n = _count(source, journal)
    archive_n = n - keep_rows
    if archive_n <= 0:
        raise ValueError('Oversized decision CSV has too few rows to rotate')
    raw_sha = _sha256_file(source)
    archive_dir = data_dir / journal.archive_dir
    archive_dir.mkdir(exist_ok=True)
    filename = f'part-{len(manifest["archives"])+1:05d}-{raw_sha[:16]}.csv.gz'
    archive = archive_dir / filename
    if archive.exists():
        raise ValueError('Archive name collision; refusing possible data overwrite')
    temp_archive = _new_temp(archive_dir, '.csv.gz')
    temp_active = _new_temp(data_dir, '.csv')
    temp_manifest = _new_temp(data_dir, '.json')
    try:
        source_stream, rows = _open_csv(source, journal)
        try:
            with gzip.open(temp_archive, 'wt', encoding='utf-8', newline='',
                           compresslevel=6) as gz, temp_active.open(
                               'w', encoding='utf-8', newline='') as live:
                out_old = csv.DictWriter(gz, fieldnames=journal.columns)
                out_new = csv.DictWriter(live, fieldnames=journal.columns)
                out_old.writeheader()
                out_new.writeheader()
                old_count = live_count = 0
                for i, row in enumerate(_safe_rows(rows)):
                    if i < archive_n:
                        out_old.writerow(row)
                        old_count += 1
                    else:
                        out_new.writerow(row)
                        live_count += 1
        finally:
            source_stream.close()
        if old_count != archive_n or live_count != keep_rows:
            raise ValueError('Decision log changed while rotating')
        src_stream, src_reader = _open_csv(source, journal)
        try:
            with gzip.open(temp_archive, 'rt', encoding='utf-8', newline='') as gz:
                archived_reader = csv.DictReader(gz, strict=True)
                if tuple(archived_reader.fieldnames or ()) != journal.columns:
                    raise ValueError('Wrong archived decision schema')
                active_stream, active_reader = _open_csv(temp_active, journal)
                try:
                    reconstructed = itertools.chain(_safe_rows(archived_reader),
                                                    _safe_rows(active_reader))
                    rebuilt = 0
                    for original in _safe_rows(src_reader):
                        if original != next(reconstructed, None):
                            raise ValueError('Archived decisions differ from original')
                        rebuilt += 1
                    if next(reconstructed, None) is not None or rebuilt != n:
                        raise ValueError('Additional or missing decisions')
                finally:
                    active_stream.close()
        finally:
            src_stream.close()
        if _sha256_file(source) != raw_sha:
            raise ValueError('Decision CSV was modified during rotation')
        if max(temp_archive.stat().st_size, temp_active.stat().st_size) >= MAX_GIT_BLOB_BYTES:
            raise ValueError('A rotated journal file exceeds the safe Git blob budget')
        item = {'file': filename, 'rows': archive_n, 'source_sha256': raw_sha,
                'sha256_gzip': _sha256_file(temp_archive),
                'created_utc': datetime.now(timezone.utc).isoformat()}
        manifest['archives'].append(item)
        manifest['archived_rows'] += archive_n
        temp_manifest.write_text(json.dumps(manifest, indent=2) + '\n',
                                 encoding='utf-8')
        os.replace(temp_archive, archive)
        os.replace(temp_manifest, manifest_path)
        os.replace(temp_active, source)
        result = verify(data_dir, journal=journal)
        return {'status': 'ROTATED', 'new_archive': filename,
                'new_archived_rows': archive_n, 'live_rows': keep_rows,
                'active_bytes': source.stat().st_size, **result}
    finally:
        for tmp in (temp_archive, temp_active, temp_manifest):
            tmp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', required=True)
    parser.add_argument('--all', action='store_true', help='rotate both decision journals')
    args = parser.parse_args()
    if args.all:
        results = {journal.source: rotate(args.data, journal=journal)
                   for journal in (SPECIALIST, SHADOW)}
        report = pathlib.Path(args.data) / 'shadow_review.md'
        if (pathlib.Path(args.data) / SHADOW.manifest).is_file() and report.is_file():
            original = report.read_text(encoding='utf-8')
            described = original.replace('every decision: shadow_decisions.csv.',
              'recent decisions: shadow_decisions.csv; older decisions: '
              'shadow_decisions_archive/ and its checksummed manifest.')
            if original != described:
                report.write_text(described, encoding='utf-8')
        print(json.dumps(results, sort_keys=True))
    else:
        print(json.dumps(rotate(args.data), sort_keys=True))


if __name__ == '__main__':
    main()
