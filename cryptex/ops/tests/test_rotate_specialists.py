import csv
import gzip
import json
import pathlib
import tempfile
import unittest
from rotate_specialists import (SOURCE, MANIFEST, ARCHIVE_DIR, EXPECTED_COLUMNS,
                                SHADOW, SHADOW_KEEP_ROWS, rotate, verify)


def rows(n):
    return [{k: (str(i) if k == 'candle_ts'
                 else 'bot'+str(i % 10) if k == 'parent'
                 else 'A, "quoted"\\nfield' if k == 'vote_details'
                 else 'x') for k in EXPECTED_COLUMNS} for i in range(n)]


def write(path, all_rows):
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=EXPECTED_COLUMNS)
        w.writeheader()
        w.writerows(all_rows)


class RotationTests(unittest.TestCase):
    def test_lossless_rotation_and_second_rotation(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / SOURCE
            initial = rows(300)
            write(p, initial)
            result = rotate(d, max_bytes=1000, keep_rows=128)
            self.assertEqual(result['status'], 'ROTATED')
            self.assertEqual(result['new_archived_rows'], 172)
            self.assertEqual(result['live_rows'], 128)
            self.assertEqual(verify(d)['archived_rows'], 172)
            with p.open(newline='', encoding='utf8') as f:
                self.assertEqual(list(csv.DictReader(f)), initial[-128:])
            self.assertEqual(rotate(d, max_bytes=10**9)['status'],
                             'OK_NO_ROTATION')
            with p.open('a', encoding='utf8', newline='') as f:
                w = csv.DictWriter(f, fieldnames=EXPECTED_COLUMNS)
                w.writerows(rows(200))
            result2 = rotate(d, max_bytes=1000, keep_rows=128)
            self.assertEqual(result2['new_archived_rows'], 200)
            self.assertEqual(verify(d)['archived_rows'], 372)
            combined = []
            for entry in json.loads((pathlib.Path(d) / MANIFEST).read_text())['archives']:
                with gzip.open(pathlib.Path(d) / ARCHIVE_DIR / entry['file'],
                               'rt', encoding='utf8', newline='') as f:
                    combined.extend(list(csv.DictReader(f)))
            with p.open(newline='', encoding='utf8') as f:
                combined.extend(list(csv.DictReader(f)))
            self.assertEqual(combined, initial + rows(200))

    def test_malformed_log_fails_without_mutation(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / SOURCE
            p.write_text('bad,header\\nabc,def\\n', encoding='utf8')
            with self.assertRaises(ValueError):
                rotate(d, max_bytes=1)
            self.assertEqual(p.read_text(encoding='utf8'),
                             'bad,header\\nabc,def\\n')

    def test_archive_tampering_fails_closed(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / SOURCE
            write(p, rows(300))
            result = rotate(d, max_bytes=1)
            a = pathlib.Path(d) / ARCHIVE_DIR / result['new_archive']
            a.write_bytes(b'tampered')
            with self.assertRaises(ValueError):
                verify(d)


class ShadowRotationTests(unittest.TestCase):
    def records(self, start, n):
        return [dict(utc=str(i), model='model'+str(i % 11), action='HOLD',
                     symbol='BTC', reason='Quoted, "reason"\\nwith newlines',
                     score='0.125', paper='True') for i in range(start,start+n)]

    def write_shadow(self, path, records, append=False):
        with path.open('a' if append else 'w', encoding='utf8', newline='') as f:
            w=csv.DictWriter(f, fieldnames=SHADOW.columns)
            if not append:
                w.writeheader()
            w.writerows(records)

    def reconstruct(self, base):
        info=json.loads((base/SHADOW.manifest).read_text())
        result=[]
        for entry in info['archives']:
            with gzip.open(base/SHADOW.archive_dir/entry['file'], 'rt',
                           encoding='utf8', newline='') as f:
                result.extend(csv.DictReader(f))
        with (base/SHADOW.source).open(newline='',encoding='utf8') as f:
            result.extend(csv.DictReader(f))
        return result

    def test_shadow_rotation_keeps_replay_cache_and_preserves_all_rows(self):
        with tempfile.TemporaryDirectory() as d:
            base=pathlib.Path(d)
            source=base/SHADOW.source
            original=self.records(0,700)
            self.write_shadow(source, original)
            # Different journal, no cross-contamination; financial ledgers unchanged.
            wallet=base/'state.json'; wallet.write_text('{"mode":"PAPER_ONLY"}')
            specialist=base/SOURCE; write(specialist, rows(20))
            originals={p:p.read_bytes() for p in (wallet,specialist)}
            result=rotate(d,journal=SHADOW,max_bytes=1)
            self.assertEqual(result['new_archived_rows'],700-SHADOW_KEEP_ROWS)
            self.assertEqual(result['live_rows'],SHADOW_KEEP_ROWS)
            self.assertEqual(self.reconstruct(base),original)
            # research_shadow.append_csv checks the current 400 cached decisions
            # by (utc,model,action,symbol); every such key remains in active tail.
            with source.open(newline='',encoding='utf8') as f:
                active=list(csv.DictReader(f))
            self.assertEqual(active[-400:],original[-400:])
            extra=self.records(700,200)
            self.write_shadow(source,extra,append=True)
            result2=rotate(d,journal=SHADOW,max_bytes=1)
            self.assertEqual(result2['archives'],2)
            self.assertEqual(self.reconstruct(base),original+extra)
            self.assertEqual(verify(d,journal=SHADOW)['archived_rows'],900-SHADOW_KEEP_ROWS)
            self.assertEqual(rotate(d,journal=SHADOW,max_bytes=10**9)['status'],'OK_NO_ROTATION')
            for p,b in originals.items(): self.assertEqual(p.read_bytes(),b)
            with self.assertRaises(ValueError):
                rotate(d,journal=SHADOW,max_bytes=1,keep_rows=399)

    def test_shadow_malformed_line_and_tampered_archive_fail_closed(self):
        with tempfile.TemporaryDirectory() as d:
            base=pathlib.Path(d); source=base/SHADOW.source
            self.write_shadow(source,self.records(0,700))
            result=rotate(d,journal=SHADOW,max_bytes=1)
            archive=base/SHADOW.archive_dir/result['new_archive']
            self.write_shadow(source,self.records(700,200),append=True)
            archive.write_bytes(b'tampered')
            original=source.read_bytes()
            with self.assertRaises(ValueError):
                rotate(d,journal=SHADOW,max_bytes=1)
            self.assertEqual(source.read_bytes(),original)
        with tempfile.TemporaryDirectory() as d:
            base=pathlib.Path(d); source=base/SHADOW.source
            self.write_shadow(source,self.records(0,700))
            with source.open('a',encoding='utf8') as f: f.write('bad,missing\\n')
            original=source.read_bytes()
            with self.assertRaises(ValueError):
                rotate(d,journal=SHADOW,max_bytes=1)
            self.assertEqual(source.read_bytes(),original)

    def test_duplicate_manifest_entry_is_never_accepted(self):
        with tempfile.TemporaryDirectory() as d:
            base=pathlib.Path(d); source=base/SHADOW.source
            self.write_shadow(source,self.records(0,700))
            rotate(d,journal=SHADOW,max_bytes=1)
            path=base/SHADOW.manifest
            info=json.loads(path.read_text())
            info['archives'].append(info['archives'][0])
            info['archived_rows']*=2
            path.write_text(json.dumps(info))
            with self.assertRaises(ValueError): verify(d,journal=SHADOW)


if __name__ == '__main__':
    unittest.main()
