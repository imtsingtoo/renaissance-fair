import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "plugins/renaissance-fair/scripts"))

import observe  # noqa: E402
import usage  # noqa: E402

NOW = "2026-01-02T00:00:00+00:00"


def asked(text):
    return {"message": {"role": "user", "content": text}}


def replied(name, tool=None, output=10, cache_read=100, **entry):
    content = [{"type": "tool_use", "id": f"{name}-call", "name": tool}] if tool else []
    tokens = {"input_tokens": 1, "output_tokens": output, "cache_read_input_tokens": cache_read}
    return entry | {
        "message": {"role": "assistant", "id": name, "usage": tokens, "content": content}
    }


def returned(name, text):
    result = {"type": "tool_result", "tool_use_id": f"{name}-call", "content": text}
    return {"message": {"role": "user", "content": [result]}}


def as_lines(*entries):
    return [json.dumps(entry) for entry in entries]


class SummariseTest(unittest.TestCase):
    def test_tokens_are_totalled_by_kind(self):
        summary = observe.summarise(as_lines(replied("a"), replied("b", cache_read=300)))
        self.assertEqual(summary["tokens"], {"fresh": 2, "cache_read": 400, "output": 20})
        self.assertEqual(summary["largest_context"], 301)

    def test_input_saved_for_an_hour_is_kept_apart(self):
        kinds = observe.token_kinds(
            {
                "cache_creation_input_tokens": 50,
                "cache_creation": {"ephemeral_1h_input_tokens": 40},
            }
        )
        self.assertEqual((kinds["cache_write"], kinds["cache_write_hour"]), (10, 40))

    def test_a_reply_written_over_several_lines_is_counted_once(self):
        summary = observe.summarise(as_lines(replied("a", "Read"), replied("a", "Read", output=30)))
        self.assertEqual((summary["replies"], summary["tokens"]["output"]), (1, 30))

    def test_what_a_tool_returned_is_charged_to_that_tool(self):
        summary = observe.summarise(as_lines(replied("a", "Read"), returned("a", "x" * 398)))
        self.assertEqual(summary["calls_by_tool"], {"Read": 1})
        self.assertEqual(summary["read_by_tool"], {"Read": 100})

    def test_the_label_says_what_the_run_was_for(self):
        summary = observe.summarise(as_lines(asked("[Implement F3 TASK-7] Build it"), asked("[Fix]")))
        self.assertEqual(
            (summary["job"], summary["feature"], summary["task"]), ("Implement", "F3", "TASK-7")
        )

    def test_unlabelled_instructions_leave_the_job_out(self):
        self.assertNotIn("job", observe.summarise(as_lines(asked("Look at [this] file"))))

    def test_the_lead_is_not_charged_for_its_agents(self):
        lines = as_lines(replied("a"), replied("b", isSidechain=True))
        self.assertEqual(observe.summarise(lines, is_lead=True)["replies"], 1)
        self.assertEqual(observe.summarise(lines)["replies"], 2)

    def test_damaged_lines_are_skipped(self):
        self.assertEqual(observe.summarise(["not json", "[]", *as_lines(replied("a"))])["replies"], 1)


class RecordTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.app = self.folder / "app"
        (self.app / ".studio").mkdir(parents=True)

    def transcript(self, *entries):
        path = self.folder / "transcript.jsonl"
        path.write_text("\n".join(as_lines(*entries)))
        return str(path)

    def record(self, **changes):
        event = {
            "hook_event_name": "SubagentStop",
            "session_id": "one",
            "cwd": str(self.app),
            "agent_id": "a1",
            "agent_type": "renaissance-fair:bruno",
            "last_assistant_message": "Built it.",
        }
        observe.record(event | changes, self.folder, NOW)
        return usage.load(self.folder, "app")

    def test_an_agents_report_and_tokens_are_recorded(self):
        [seen] = self.record(agent_transcript_path=self.transcript(replied("a")))
        self.assertEqual((seen["report"], seen["tokens"]["output"]), ("Built it.", 10))

    def test_the_lead_session_is_recorded_when_it_stops(self):
        path = self.transcript(replied("a"))
        [seen] = self.record(hook_event_name="Stop", transcript_path=path)
        self.assertEqual((seen["agent"], seen["tokens"]["output"]), ("lead", 10))

    def test_a_missing_transcript_still_leaves_the_report(self):
        [seen] = self.record(agent_transcript_path="/nowhere")
        self.assertEqual(seen["report"], "Built it.")
        self.assertIn("1 runs left no transcript", usage.report("app", [seen]))

    def test_other_projects_are_not_watched(self):
        self.assertEqual(self.record(cwd=str(self.folder)), [])

    def test_a_worktree_counts_towards_the_same_app(self):
        worktree = self.folder / "app-task-7"
        (worktree / ".studio").mkdir(parents=True)
        (worktree / ".studio/features.json").write_text('{"app": "app"}')
        self.assertEqual(len(self.record(cwd=str(worktree))), 1)

    def test_an_agent_that_stops_twice_is_counted_once(self):
        self.record(agent_transcript_path=self.transcript(replied("a")))
        path = self.transcript(replied("a"), replied("b"))
        [seen] = self.record(agent_transcript_path=path)
        self.assertEqual(seen["replies"], 2)


class ReportTest(unittest.TestCase):
    def observation(self, agent, output, **details):
        return {"agent": agent, "tokens": {"cache_read": 1000, "output": output}} | details

    def test_agents_are_ranked_by_cost(self):
        text = usage.report(
            "app",
            [
                self.observation("renaissance-fair:vero", 10),
                self.observation("renaissance-fair:bruno", 90),
            ],
        )
        self.assertIn("| bruno | 1 | 1,090 | 90 | 83% |", text)
        self.assertIn("| vero | 1 | 1,010 | 10 | 17% |", text)
        self.assertLess(text.index("| bruno |"), text.index("| vero |"))

    def test_a_cheaper_model_takes_a_smaller_share(self):
        opus = self.observation("renaissance-fair:bruno", 90, model="claude-opus-5-5")
        sonnet = self.observation("renaissance-fair:luca", 90, model="claude-sonnet-5-5")
        text = usage.report("app", [opus, sonnet])
        self.assertIn("| bruno | 1 | 1,090 | 90 | 67% |", text)
        self.assertIn("| luca | 1 | 1,090 | 90 | 33% |", text)

    def test_features_and_jobs_are_shown(self):
        text = usage.report("app", [self.observation("lead", 1, job="Fix", feature="F2")])
        self.assertIn("| F2 | 1 |", text)
        self.assertIn("| lead: Fix | 1 |", text)

    def test_nothing_recorded_is_said_plainly(self):
        self.assertIn("No agent runs recorded", usage.report("app", []))


if __name__ == "__main__":
    unittest.main()
