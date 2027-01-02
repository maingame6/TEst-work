import datetime as dt
import base64
import contextlib
import io
import json
import tempfile
from unittest import mock
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from monitor import (examine, wide_recovery_due, paper_recovery_authorized,
                     depth_recovery_due, paper_recovery_due, main)
from research_window import PILOT_END

UTC=dt.timezone.utc
NOW=dt.datetime(2026,11,1,8,45,tzinfo=UTC)

def state(age):
    return {"mode":"PAPER_ONLY","guardrails":{"live_orders_enabled":False},"last_run":(NOW-dt.timedelta(seconds=age)).isoformat(),
            "last_ts":int(NOW.timestamp())-600}

CONT={"mode":"PAPER_ONLY","live_orders":False,"coverage_pct":98.214,"missing_intervals":2}

class WatchdogTests(unittest.TestCase):
    def test_healthy(self):
        self.assertEqual(examine(state(310),CONT,NOW)["severity"],"OK")
    def test_warn(self):
        self.assertEqual(examine(state(520),CONT,NOW)["severity"],"WARN")
    def test_recovery(self):
        r=examine(state(750),CONT,NOW)
        self.assertEqual(r["severity"],"STALE")
        self.assertTrue(r["recovery_requested"])
    def test_critical(self):
        self.assertEqual(examine(state(1600),CONT,NOW)["severity"],"CRITICAL")
    def test_never_dispatch_live_money(self):
        with self.assertRaises(ValueError):
            examine({**state(800),"mode":"LIVE"},CONT,NOW)
    def test_reject_missing_continuity(self):
        with self.assertRaises(ValueError):
            examine(state(800),{},NOW)

    def test_bad_candle_or_unsafe_report_fails_closed(self):
        for change in ({"last_ts":float("nan")}, {"last_ts":True},
                       {"last_ts":state(800)["last_ts"]+1},
                       {"guardrails":{"live_orders_enabled":True}}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                examine({**state(800),**change},CONT,NOW)
        for change in ({"live_orders":True},{"missing_intervals":True},
                       {"last_candle_ts":state(800)["last_ts"]-300},
                       {"coverage_pct":float("nan")},
                       {"observed_candles":1,"expected_candles":3}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                examine(state(800),{**CONT,**change},NOW)

    def test_actual_style_rounded_coverage_is_accepted(self):
        continuity={**CONT,"coverage_pct":80.487,"missing_intervals":3485,
                    "observed_candles":14375,"expected_candles":17860,
                    "last_candle_ts":state(800)["last_ts"]}
        self.assertEqual(examine(state(800),continuity,NOW)["severity"],"STALE")


class PaperDispatchTests(unittest.TestCase):
    def report(self, created_minutes=30, updated_minutes=15, status="completed"):
        return {"status":status,"head_branch":"main",
                "created_at":(NOW-dt.timedelta(minutes=created_minutes)).isoformat(),
                "updated_at":(NOW-dt.timedelta(minutes=updated_minutes)).isoformat()}

    def test_paper_dispatch_is_bounded(self):
        self.assertTrue(paper_recovery_due(NOW,[])[0])
        self.assertFalse(paper_recovery_due(PILOT_END,[])[0])

    def test_never_duplicate_long_running_or_queued_paper_writer(self):
        for status in ("in_progress","queued","waiting","requested","pending"):
            run=self.report(40,30,status)
            with self.subTest(status=status):
                self.assertFalse(paper_recovery_due(NOW,[run])[0])

    def test_recent_completed_failure_waits_for_cooldown(self):
        run=self.report(40,1)
        run["conclusion"]="failure"
        self.assertFalse(paper_recovery_due(NOW,[run])[0])
        self.assertTrue(paper_recovery_due(NOW,[self.report(40,6)])[0])

    def test_unknown_or_future_run_list_fails_closed(self):
        for runs in (None,{},[{}],[self.report(10,-10)],
                     [self.report(2,4)],[self.report(30,15,"unknown")]):
            with self.subTest(runs=runs):
                self.assertFalse(paper_recovery_due(NOW,runs)[0])


class PaperDispatchIntegrationTests(unittest.TestCase):
    AUTH={"schema":1,"mode":"PAPER_ONLY","writer":"github","epoch":1,
          "pending_writer":None,"approved_server_droplet_id":"610231290",
          "protected_csgorisky_droplet_id":"612199466"}

    def invoke(self, now, runs, latest):
        with tempfile.TemporaryDirectory() as d:
            base=Path(d)
            for name, record in (("state",state(800)),("continuity",CONT),
                                 ("authority",self.AUTH)):
                (base/name).write_text(json.dumps(record))
            argv=["--state",str(base/"state"),"--continuity",str(base/"continuity"),
                  "--authority",str(base/"authority"),"--output",str(base/"heartbeat"),
                  "--recover"]
            responses=[mock.Mock(stdout=json.dumps({"workflow_runs":runs})),
                       mock.Mock(stdout=base64.b64encode(json.dumps(latest).encode()).decode()),
                       mock.Mock(stdout="")]
            with mock.patch("monitor.subprocess.run",side_effect=responses) as dispatch, contextlib.redirect_stdout(io.StringIO()):
                try: main(argv, now_fn=lambda:now)
                except SystemExit as exc: self.assertEqual(exc.code,1)
            return json.loads((base/"heartbeat").read_text()),dispatch.call_args_list

    def test_recheck_authority_then_dispatch_exactly_once(self):
        result,calls=self.invoke(NOW,[],self.AUTH)
        self.assertEqual(len(calls),3)
        self.assertIn("dispatches",calls[-1].args[0][4])
        self.assertTrue(result["dispatch_accepted"])

    def test_changed_authority_epoch_or_drain_never_dispatch(self):
        for latest in ({**self.AUTH,"epoch":2},{**self.AUTH,"writer":"drain"}):
            result,calls=self.invoke(NOW,[],latest)
            self.assertEqual(len(calls),2)
            self.assertFalse(result["dispatch_attempted"])
            self.assertIn("Authority",result["dispatch_skip_reason"])

    def test_expired_cutoff_never_queries_or_dispatches(self):
        result,calls=self.invoke(PILOT_END,[],self.AUTH)
        self.assertEqual(calls,[])
        self.assertFalse(result["dispatch_attempted"])
        self.assertIn("window ended",result["dispatch_skip_reason"])


class WideRecoveryTests(unittest.TestCase):
    def report(self,minutes):
        return {"mode":"PAPER_ONLY","not_real_orders":True,
                "generated_at":(NOW-dt.timedelta(minutes=minutes)).isoformat()}

    def test_fresh_scan_not_restarted(self):
        self.assertFalse(wide_recovery_due(self.report(40),NOW,[]))

    def test_stale_scan_can_recover(self):
        self.assertTrue(wide_recovery_due(self.report(130),NOW,[]))

    def test_recent_completed_scan_prevents_retrigger(self):
        run={"created_at":(NOW-dt.timedelta(minutes=8)).isoformat(),
             "status":"completed"}
        self.assertFalse(wide_recovery_due(self.report(150),NOW,[run]))

    def test_active_long_running_scan_prevents_duplicate(self):
        run={"created_at":(NOW-dt.timedelta(minutes=110)).isoformat(),
             "status":"in_progress"}
        self.assertFalse(wide_recovery_due(self.report(180),NOW,[run]))

    def test_unknown_and_live_reports_block(self):
        with self.assertRaises(ValueError):
            wide_recovery_due({"mode":"LIVE","not_real_orders":False,
                               "generated_at":NOW.isoformat()},NOW,[])

    def test_owner_requested_resume_restarts_stale_public_scan(self):
        now=dt.datetime(2026,12,27,tzinfo=UTC)
        old={"mode":"PAPER_ONLY","not_real_orders":True,
             "generated_at":dt.datetime(2026,12,20,tzinfo=UTC).isoformat()}
        self.assertTrue(wide_recovery_due(old,now,[]))

    def test_pilot_deadline_blocks(self):
        late=PILOT_END
        old={"mode":"PAPER_ONLY","not_real_orders":True,
             "generated_at":(late-dt.timedelta(hours=3)).isoformat()}
        self.assertFalse(wide_recovery_due(old,late,[]))
        self.assertTrue(wide_recovery_due(old,late-dt.timedelta(minutes=1),[]))

class DepthRecoveryTests(unittest.TestCase):
    def report(self, minutes):
        return {"mode":"PAPER_ONLY","real_orders":False,
                "no_paper_portfolio_mutation":True,"markets_targeted":15,
                "generated_at":(NOW-dt.timedelta(minutes=minutes)).isoformat()}

    def test_fresh_report_needs_no_dispatch(self):
        self.assertFalse(depth_recovery_due(self.report(20),NOW,[]))
    def test_stale_report_dispatches_once(self):
        self.assertTrue(depth_recovery_due(self.report(49),NOW,[]))
    def test_recent_success_prevents_duplication(self):
        run={"status":"completed","created_at":(NOW-dt.timedelta(minutes=5)).isoformat()}
        self.assertFalse(depth_recovery_due(self.report(90),NOW,[run]))
    def test_existing_active_run_prevents_duplication(self):
        run={"status":"in_progress","created_at":(NOW-dt.timedelta(minutes=25)).isoformat()}
        self.assertFalse(depth_recovery_due(self.report(90),NOW,[run]))
    def test_bad_data_never_requests_restart(self):
        bad=self.report(100);bad["real_orders"]=True
        with self.assertRaises(ValueError):depth_recovery_due(bad,NOW,[])
    def test_pilot_deadline(self):
        now=PILOT_END
        old=self.report(90)
        self.assertFalse(depth_recovery_due(old,now,[]))
        self.assertTrue(depth_recovery_due(old,now-dt.timedelta(minutes=1),[]))

class WriterWatchdogTests(unittest.TestCase):
    def authority(self,writer):
        return {"schema":1,"mode":"PAPER_ONLY","writer":writer,
                "pending_writer":None if writer!="drain" else "server",
                "approved_server_droplet_id":"610231290",
                "protected_csgorisky_droplet_id":"612199466"}
    def test_github_can_recover_only_when_github_is_owner(self):
        self.assertTrue(paper_recovery_authorized(self.authority("github")))
        self.assertFalse(paper_recovery_authorized(self.authority("server")))
        self.assertFalse(paper_recovery_authorized(self.authority("drain")))
        self.assertFalse(paper_recovery_authorized({}))
    def test_live_or_wrong_csgorisky_host_blocks_recovery(self):
        a=self.authority("github");a["mode"]="LIVE"
        self.assertFalse(paper_recovery_authorized(a))
        a=self.authority("github");a["protected_csgorisky_droplet_id"]="610231290"
        self.assertFalse(paper_recovery_authorized(a))

if __name__=="__main__":
    unittest.main()
