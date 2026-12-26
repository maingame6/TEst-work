"""Shared UTC cutoff for the bounded CRYPTEX paper-research recovery."""

import datetime as dt


# Prior bounded window ended 2026-12-21. Owner requested a paper-only
# restart on 2026-12-26; retain historical observations and missing intervals.
# This recovery deadline does not move any frozen evaluation thresholds.
PILOT_END = dt.datetime(2027, 1, 4, tzinfo=dt.timezone.utc)
