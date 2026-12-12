#!/usr/bin/env python3
"""Self-test for the tools. Every regression test names the bug it prevents.

Run: python3 tools/selftest.py     (stdlib unittest, no network, no writes outside a temp dir)
"""
import copy
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCRIPTS = os.path.join(ROOT, "skills", "personal-accelerator", "scripts")
sys.path.insert(0, HERE)
sys.path.insert(0, SCRIPTS)
import accel_core as core  # noqa: E402
import build  # noqa: E402
import chats  # noqa: E402
import check_package  # noqa: E402
import dash_gate  # noqa: E402
import folders  # noqa: E402
import package_skill  # noqa: E402
import resources  # noqa: E402
import resources_lib  # noqa: E402
import timelog  # noqa: E402
import validate  # noqa: E402

CANON = build.load_canon()
BASE = {"task": "t", "per_month": 4, "minutes": 60, "structure": 3, "context": 3,
        "checkability": 3, "safety": 3, "value": 3}


def task(**over):
    row = dict(BASE)
    row.update(over)
    return row


class ScoringTests(unittest.TestCase):
    def test_all_fives_is_100_and_all_ones_is_floored(self):
        """Prevents a scale bug where the best task cannot reach 100 or the worst reports 0."""
        top = core.score_task(CANON, task(per_month=30, minutes=240, structure=5, context=5, checkability=5, safety=5, value=5))
        low = core.score_task(CANON, task(per_month=0.05, minutes=5, structure=1, context=1, checkability=1, safety=1, value=1))
        self.assertEqual(top["score"], 100)
        self.assertEqual(low["score"], 1)

    def test_half_points_round_up(self):
        """Prevents Python's round-half-to-even from scoring 47.5 as 48 here and 62.5 as 62 elsewhere."""
        self.assertEqual(core.half_up(62.5), 63)
        self.assertEqual(core.half_up(47.5), 48)

    def test_monthly_is_three_and_weekly_is_four(self):
        """Prevents an off-by-one at the frequency boundaries, where a monthly task scored as 'a few times a year'."""
        self.assertEqual(core.derive(CANON, "frequency", 1), 3)
        self.assertEqual(core.derive(CANON, "frequency", 4), 4)
        self.assertEqual(core.derive(CANON, "time_cost", 60), 3)
        self.assertEqual(core.derive(CANON, "time_cost", 180), 4)

    def test_regulated_data_always_keeps_human(self):
        """Prevents the bug where a high score overrides the regulated-data gate."""
        r = core.score_task(CANON, task(per_month=30, minutes=240, structure=5, context=5, checkability=5, safety=5, value=5, regulated="yes"))
        self.assertEqual(r["final"], "KEEP_HUMAN")
        self.assertIn("G1", r["gates"])
        self.assertFalse(r["ten_x"])
        self.assertEqual(r["hours_back"], 0)

    def test_gates_never_raise_a_result(self):
        """Prevents a gate ceiling from lifting a low-scoring task up to the ceiling."""
        r = core.score_task(CANON, task(per_month=0.1, minutes=5, structure=1, context=1, checkability=3, safety=3, value=1, core_skill="yes"))
        self.assertEqual(r["band"], "KEEP_HUMAN")
        self.assertEqual(r["final"], "KEEP_HUMAN")

    def test_unverifiable_work_cannot_be_automated(self):
        """Prevents recommending automation for output nobody can cheaply check."""
        r = core.score_task(CANON, task(per_month=30, minutes=240, structure=5, context=5, checkability=2, safety=5, value=5))
        self.assertEqual(r["band"], "AUTOMATE")
        self.assertEqual(r["final"], "ASSIST")
        self.assertIn("G4", r["gates"])

    def test_core_skill_caps_at_build(self):
        """Prevents automating away the expertise a person is paid for."""
        r = core.score_task(CANON, task(per_month=30, minutes=240, structure=5, context=5, checkability=5, safety=5, value=5, core_skill="y"))
        self.assertEqual(r["final"], "BUILD")

    def test_out_of_range_points_are_rejected(self):
        """Prevents a typo such as 6 or 0 from silently inflating or deflating a score."""
        with self.assertRaises(ValueError):
            core.score_task(CANON, task(structure=6))
        with self.assertRaises(ValueError):
            core.score_task(CANON, task(value=0))

    def test_blank_rows_are_reported_not_guessed(self):
        """Prevents a half-filled inventory row from being scored as if blanks were low scores."""
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "t.csv")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write("task,per_month,minutes,structure,context,checkability,safety,value\nA,4,60,,,,,\nB,4,60,3,3,3,3,3\n")
            scored, unscored = core.score_file(CANON, path)
        self.assertEqual([r["task"] for r in scored], ["B"])
        self.assertEqual(unscored[0]["task"], "A")

    def test_example_has_exactly_one_ten_x_candidate(self):
        """Prevents rubric edits from quietly changing the worked example the docs describe."""
        scored, unscored = core.score_file(CANON, os.path.join(ROOT, "examples", "maya-tasks.csv"))
        self.assertEqual(unscored, [])
        self.assertEqual([r["task"] for r in scored if r["ten_x"]], ["Weekly client status report"])
        by = {r["task"]: r for r in scored}
        self.assertEqual(by["Invoice reconciliation"]["final"], "KEEP_HUMAN")
        self.assertEqual(by["Pricing a new retainer"]["final"], "ASSIST")
        self.assertEqual(by["Pricing a new retainer"]["gates"], ["G2"])


class PlacementTests(unittest.TestCase):
    def answers(self, observed, evidence="VERIFIED"):
        return {"dimensions": {d["id"]: {"observed": observed, "stated": 4, "evidence": evidence}
                               for d in CANON["maturity"]["dimensions"]}}

    def test_self_report_never_raises_the_index(self):
        """Prevents the bug where a confident self-rating lifts a person into a level their work does not show."""
        r = core.place(CANON, self.answers(0))
        self.assertEqual(r["index"], 1)
        self.assertEqual(r["computed"], "Beginner")

    def test_thin_evidence_drops_one_level(self):
        """Prevents an unverified interview from handing someone an Expert package."""
        r = core.place(CANON, self.answers(4, "STATED"))
        self.assertEqual(r["computed"], "Expert")
        self.assertEqual(r["confidence"], "Low")
        self.assertEqual(r["working"], "Advanced")

    def test_beginner_cannot_drop_below_beginner(self):
        """Prevents an index error when a Low-confidence Beginner is lowered one level."""
        r = core.place(CANON, self.answers(0, "STATED"))
        self.assertEqual(r["working"], "Beginner")

    def test_self_automation_flag(self):
        """Prevents missing the pattern of heavy automation with almost no checking."""
        a = self.answers(2)
        a["dimensions"]["automation"]["observed"] = 4
        a["dimensions"]["discernment"]["observed"] = 1
        self.assertIn("SELF_AUTOMATION", core.place(CANON, a)["flags"])

    def test_example_person_is_intermediate_with_high_confidence(self):
        """Prevents canon edits from silently moving the worked example to another level."""
        with open(os.path.join(ROOT, "examples", "maya-placement.json"), encoding="utf-8") as fh:
            r = core.place(CANON, json.load(fh))
        self.assertEqual((r["index"], r["working"], r["confidence"]), (30, "Intermediate", "High"))


class AnalysisToolTests(unittest.TestCase):
    def test_timelog_groups_dated_names(self):
        """Prevents 'Status report 09 Oct' and 'Status report 16 Oct' being counted as two different tasks."""
        rows = [{"date": "2026-10-09", "task": "Status report 09 Oct", "minutes": "50"},
                {"date": "2026-10-16", "task": "Status report 16 Oct", "minutes": "60"},
                {"date": "2026-10-23", "task": "status report 23 oct", "minutes": "55"}]
        items, span = timelog.summarise(rows)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["minutes"], 55)
        self.assertEqual(items[0]["evidence"], "VERIFIED")
        self.assertEqual(span, 21)
        self.assertEqual(items[0]["per_month"], 4.3)

    def test_timelog_marks_rare_tasks_uncorroborated(self):
        """Prevents a task seen once in a log from being presented as an established pattern."""
        items, _ = timelog.summarise([{"date": "2026-10-09", "task": "Invoice run", "minutes": "120"}])
        self.assertEqual(items[0]["evidence"], "UNCORROBORATED")

    def test_folder_scan_groups_versions_and_never_opens_files(self):
        """Prevents version and date suffixes from hiding a recurring document family."""
        self.assertEqual(folders.family_key("Status Report 2026-11-14 v2 FINAL.docx"),
                         folders.family_key("status_report_2026-10-03.docx"))
        with tempfile.TemporaryDirectory() as tmp:
            for n in ("Board pack Q1 2026.pptx", "Board pack Q2 2026.pptx", "Board pack Q3 2026 final.pptx", "notes.txt"):
                open(os.path.join(tmp, n), "w").close()
            families, total = folders.scan(tmp)
            report = folders.render(tmp, families, total, 3)
        self.assertEqual(total, 4)
        self.assertIn("| board pack | .pptx | 3 |", report)

    def test_folder_scan_reports_inconclusive_when_empty(self):
        """Prevents an empty scan from reading as 'you have no recurring work'."""
        with tempfile.TemporaryDirectory() as tmp:
            families, total = folders.scan(tmp)
            self.assertIn("INCONCLUSIVE", folders.render(tmp, families, total, 3))

    def test_chat_scan_never_prints_message_bodies(self):
        """Prevents a privacy leak where the chat scanner echoes what the person wrote."""
        secret = "my salary is 123456 and the client is Acme"
        convs = [{"name": "Weekly status report draft", "created_at": "2026-10-0%dT10:00:00Z" % i,
                  "chat_messages": [{"sender": "human", "text": "please draft the weekly status report for " + secret},
                                    {"sender": "assistant", "text": "reply " + secret}]} for i in range(1, 5)]
        report = chats.render(chats.analyse(convs, use_openers=True))
        self.assertNotIn("123456", report)
        self.assertNotIn("Acme", report)
        self.assertIn("please draft the weekly status report for", report)
        self.assertIn("status report", report)

    def test_chat_scan_titles_only_by_default(self):
        """Prevents the default mode from reading any message text at all."""
        convs = [{"title": "Proposal outline", "create_time": 1790000000, "mapping": {}}] * 3
        result = chats.analyse(convs)
        self.assertEqual(sum(result["openers"].values()), 0)

    def test_chat_scan_unknown_file_is_inconclusive(self):
        """Prevents an unrecognised export layout from producing an empty but confident report."""
        self.assertIn("INCONCLUSIVE", chats.render(chats.analyse([{"foo": 1}])))


class PackageCheckTests(unittest.TestCase):
    def good(self):
        with open(os.path.join(ROOT, "examples", "maya-package.md"), encoding="utf-8") as fh:
            return fh.read()

    def test_example_package_passes(self):
        """Prevents shipping a worked example that fails the project's own checker."""
        self.assertEqual(check_package.check(self.good(), CANON, "intermediate"), [])

    def test_missing_section_is_found(self):
        """Prevents a package from leaving out the guardrails section unnoticed."""
        text = re.sub(r"## 8\. Guardrails and Privacy Checklist", "## 8. Other", self.good())
        self.assertTrue(any("guardrails" in f for f in check_package.check(text, CANON)))

    def test_promise_wording_is_found(self):
        """Prevents a package from promising results the method cannot guarantee."""
        self.assertTrue(any("promise" in f for f in check_package.check(self.good() + "\nThis is guaranteed.\n", CANON)))

    def test_beginner_cap_is_enforced(self):
        """Prevents overwhelming a Beginner with a ten-item opportunity list."""
        self.assertTrue(any("cap" in f for f in check_package.check(self.good(), CANON, "beginner")))


class ResourceLibraryTests(unittest.TestCase):
    def test_quadra_scores_reproduce_from_metrics_and_weights(self):
        """Prevents publishing a score table whose totals do not follow from its own metric values and weights."""
        quadra, directory, findings = resources_lib.load_quadra()
        self.assertEqual(findings, [])
        self.assertEqual(len(quadra), 17)
        top = min(quadra, key=lambda r: r["rank"])
        self.assertEqual((top["name"], top["quadrant"]), ("OpenAI Academy", "Leader"))
        self.assertGreater(len(directory), 40)

    def test_quadrant_follows_the_midline(self):
        """Prevents a resource being labelled a Leader when one of its axes is under the 65 midline."""
        self.assertEqual(resources_lib.quadrant(80.3, 61.8), "Challenger")
        self.assertEqual(resources_lib.quadrant(63.0, 84.3), "Visionary")
        self.assertEqual(resources_lib.quadrant(65.0, 65.0), "Leader")
        self.assertEqual(resources_lib.quadrant(63.0, 56.8), "Niche Player")

    def test_library_and_validator_agree(self):
        """Prevents a malformed supplement entry or internal strategy text from reaching the published library."""
        self.assertEqual(validate.check_resources(), [])

    def test_finder_filters_and_never_recommends_unopened_addresses_when_asked(self):
        """Prevents the finder from returning an entry whose address nobody opened when --confirmed is set."""
        data = resources.load()
        rows = resources.pick(data["resources"], level="beginner", free=True, confirmed=True)
        self.assertTrue(rows)
        self.assertTrue(all(r["level"] == "Beginner" and r["free"] and r["url_status"] != "not_opened" for r in rows))
        lead = resources.pick(data["resources"], dimension="discernment")
        self.assertEqual(lead[0]["dimensions"][0], "Discernment")

    def test_free_trial_is_not_free(self):
        """Prevents a paid subscription with a free trial being offered to someone who asked for free resources."""
        self.assertFalse(resources_lib.is_free("Subscription; 1-month free trial [U]"))
        self.assertTrue(resources_lib.is_free("Free to audit; paid certificate [C]"))
        self.assertFalse(resources_lib.is_free("$49/month after 7-day trial"))

    def test_finder_empty_result_is_inconclusive(self):
        """Prevents an empty filter result reading as 'no such resource exists'."""
        data = resources.load()
        self.assertIn("INCONCLUSIVE", resources.render(data, resources.pick(data["resources"], level="expert", free=True)))


class RepoTests(unittest.TestCase):
    def test_canon_and_skill_are_valid(self):
        """Prevents shipping a canon or skill that breaks a design invariant."""
        self.assertEqual(validate.check_canon(CANON), [])
        self.assertEqual(validate.check_skill(CANON), [])
        self.assertEqual(validate.check_prompts(CANON), [])

    def test_weights_must_sum_to_100(self):
        """Prevents a weight edit that makes scores exceed or fall short of the 100 scale."""
        c = copy.deepcopy(CANON)
        c["suitability"]["dimensions"][0]["weight"] = 20
        self.assertTrue(any("sum to 100" in v for v in validate.check_canon(c)))

    def test_band_gap_is_rejected(self):
        """Prevents a score that falls between two bands and has no disposition."""
        c = copy.deepcopy(CANON)
        c["suitability"]["dispositions"][1]["min"] = 65
        self.assertTrue(any("no gap" in v for v in validate.check_canon(c)))

    def test_gate_cannot_raise(self):
        """Prevents a gate being configured to push a task up to Automate."""
        c = copy.deepcopy(CANON)
        c["suitability"]["gates"][0]["effect"] = "AUTOMATE"
        self.assertTrue(any("never raise" in v for v in validate.check_canon(c)))

    def test_derived_files_match_sources(self):
        """Prevents a hand edit to a generated file from surviving."""
        self.assertEqual(build.main(["--check"]), 0)

    def test_links_resolve(self):
        """Prevents a README or docs link that points at a file that was renamed."""
        self.assertEqual(validate.check_links(), [])

    def test_package_gate_compares_contents_not_compressed_bytes(self):
        """Prevents the gate failing in CI because another zlib version compresses the same files to different bytes."""
        import io
        import zipfile
        data, _ = package_skill.build_bytes()
        files = package_skill.contents(data)
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as zf:
            for name in sorted(files):
                zf.writestr(name, files[name])
        self.assertNotEqual(buf.getvalue(), data)
        self.assertEqual(package_skill.contents(buf.getvalue()), files)
        self.assertIsNone(package_skill.contents(b"not a zip"))

    def test_figures_are_paired_catalogued_and_used(self):
        """Prevents an orphan figure, or a figure shipped as PNG with no editable SVG source."""
        self.assertEqual(validate.check_figures(), [])

    def test_dash_gate_catches_a_dash_in_json(self):
        """Prevents the dash rule being bypassed inside a JSON string, which a parsed-value check would miss."""
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "x.json"), "wb") as fh:
                fh.write(b'{"a": "one \xe2\x80\x94 two"}')
            self.assertEqual(len(dash_gate.scan(tmp)), 1)
        self.assertEqual(dash_gate.scan(ROOT), [])

    def test_skill_archive_is_deterministic_and_rooted(self):
        """Prevents an upload failure from zipping the files without their folder, and CI noise from changing bytes."""
        self.assertEqual(package_skill.main(["--check"]), 0)
        a, count = package_skill.build_bytes()
        b, _ = package_skill.build_bytes()
        self.assertEqual(a, b)
        import io
        import zipfile
        names = zipfile.ZipFile(io.BytesIO(a)).namelist()
        self.assertEqual(len(names), count)
        self.assertIn("personal-accelerator/SKILL.md", names)
        self.assertTrue(all(n.startswith("personal-accelerator/") for n in names))

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_browser_tool_scores_like_python(self):
        """Prevents the Leverage Finder page from ranking tasks differently from score.py."""
        with open(os.path.join(ROOT, "docs", "tools", "leverage-finder.html"), encoding="utf-8") as fh:
            html = fh.read()
        js = re.search(r"// SCORE-START(.*?)// SCORE-END", html, re.S).group(1)
        rows = core.read_tasks(os.path.join(ROOT, "examples", "maya-tasks.csv"))
        cases = []
        for r in rows:
            t = {k: (float(r[k]) if k in ("per_month", "minutes") else int(r[k])) for k in
                 ("per_month", "minutes", "structure", "context", "checkability", "safety", "value")}
            t.update(task=r["task"], regulated=core.is_yes(r["regulated"]), frontier=core.is_yes(r["frontier"]),
                     core_skill=core.is_yes(r["core_skill"]))
            cases.append(t)
        script = (js + "\nvar canon = " + json.dumps(CANON) + ";\nvar cases = " + json.dumps(cases)
                  + ";\nconsole.log(JSON.stringify(cases.map(function (t) { return scoreTask(canon, t); })));\n")
        out = subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True).stdout
        for row, got in zip(rows, json.loads(out)):
            want = core.score_task(CANON, row)
            self.assertEqual((got["score"], got["final"], got["gates"]), (want["score"], want["final"], want["gates"]), row["task"])
            self.assertAlmostEqual(got["hours_back"], want["hours_back"], places=6)


if __name__ == "__main__":
    unittest.main(verbosity=1)
