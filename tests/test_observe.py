import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "plugins/app-studio/scripts"))

import observe  # noqa: E402

NOW = "2026-01-01T00:00:00+00:00"


def reply(name, *tools, output=10, context=100):
    return json.dumps(
        {
            "message": {
                "role": "assistant",
                "id": name,
                "usage": {"output_tokens": output, "cache_read_input_tokens": context},
                "content": [{"type": "tool_use", "name": tool} for tool in tools],
            }
        }
    )


class ObserveTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.app = self.folder / "app"
        (self.app / ".studio").mkdir(parents=True)

    def recorded(self, **changes):
        event = {
            "session_id": "one",
            "cwd": str(self.app),
            "agent_type": "app-studio:bruno",
            "last_assistant_message": "Built it.",
        }
        observe.record(event | changes, self.folder, NOW)
        log = self.folder / "observations/one.jsonl"
        return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []

    def test_an_agents_report_and_effort_are_recorded(self):
        transcript = self.folder / "bruno.jsonl"
        transcript.write_text("\n".join([reply("a", "Read"), "not json", reply("b", context=300)]))
        [seen] = self.recorded(agent_transcript_path=str(transcript))
        self.assertEqual(seen["report"], "Built it.")
        self.assertEqual((seen["replies"], seen["tool_calls"]), (2, 1))
        self.assertEqual((seen["output_tokens"], seen["largest_context"]), (20, 300))

    def test_a_reply_written_over_several_lines_is_counted_once(self):
        effort = observe.effort([reply("a", "Read"), reply("a", "Write")])
        self.assertEqual((effort["replies"], effort["tool_calls"]), (1, 2))
        self.assertEqual(effort["output_tokens"], 10)

    def test_a_missing_transcript_still_leaves_the_report(self):
        [seen] = self.recorded(agent_transcript_path="/nowhere")
        self.assertEqual(seen["report"], "Built it.")

    def test_leon_does_not_watch_leon(self):
        self.assertEqual(self.recorded(agent_type="app-studio:leon"), [])

    def test_other_projects_are_not_watched(self):
        self.assertEqual(self.recorded(cwd=str(self.folder)), [])

    def test_work_in_a_subfolder_of_the_app_is_watched(self):
        inside = self.app / "src"
        inside.mkdir()
        self.assertEqual(len(self.recorded(cwd=str(inside))), 1)


if __name__ == "__main__":
    unittest.main()
