import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "plugins/renaissance-fair/scripts"))

import studio  # noqa: E402


class LedgerTest(unittest.TestCase):
    def setUp(self):
        self.ledger = studio.new_ledger("demo")
        self.first = self.add("Create a plan")

    def add(self, title, depends_on=()):
        return studio.add(self.ledger, title, "story", ["one", "two"], "owner", depends_on)

    def approve(self, feature_id):
        studio.approve(self.ledger, feature_id, "yes, build it", "2026-01-01")

    def finish(self, feature_id):
        studio.start(self.ledger, feature_id)
        for number in (1, 2):
            studio.verify(self.ledger, f"{feature_id}.{number}", "pass", "saw it work")
        studio.accept(self.ledger, feature_id)

    def test_unapproved_feature_is_never_offered_or_started(self):
        self.assertIsNone(studio.next_feature(self.ledger))
        with self.assertRaises(studio.LedgerError):
            studio.start(self.ledger, self.first)

    def test_approval_requires_the_owners_words(self):
        with self.assertRaises(studio.LedgerError):
            studio.approve(self.ledger, self.first, "  ", "2026-01-01")

    def test_feature_is_accepted_only_when_every_criterion_passes(self):
        self.approve(self.first)
        studio.start(self.ledger, self.first)
        studio.verify(self.ledger, "F1.1", "pass", "saw it work")
        studio.verify(self.ledger, "F1.2", "fail", "button does nothing")
        with self.assertRaisesRegex(studio.LedgerError, "F1.2"):
            studio.accept(self.ledger, self.first)
        studio.verify(self.ledger, "F1.2", "pass", "fixed")
        studio.accept(self.ledger, self.first)
        self.assertEqual(studio.problems(self.ledger), [])

    def test_a_result_needs_evidence(self):
        self.approve(self.first)
        studio.start(self.ledger, self.first)
        with self.assertRaises(studio.LedgerError):
            studio.verify(self.ledger, "F1.1", "pass", "")

    def test_editing_scope_after_approval_is_caught(self):
        self.approve(self.first)
        studio.find(self.ledger, self.first)["criteria"].pop()
        self.assertIn("scope changed", studio.problems(self.ledger)[0])
        with self.assertRaisesRegex(studio.LedgerError, "changed after approval"):
            studio.start(self.ledger, self.first)

    def test_revising_scope_withdraws_approval_and_old_results(self):
        self.approve(self.first)
        self.finish(self.first)
        studio.revise(self.ledger, self.first, criteria=["one", "two", "three"])
        feature = studio.find(self.ledger, self.first)
        self.assertEqual(feature["status"], "proposed")
        self.assertIsNone(feature["approval"])
        self.assertEqual(len(studio.unproven_criteria(feature)), 3)

    def test_feature_waits_until_its_dependency_is_approved(self):
        second = self.add("Send reminders", [self.first])
        self.approve(second)
        self.assertIsNone(studio.next_feature(self.ledger))
        with self.assertRaisesRegex(studio.LedgerError, "waits for F1"):
            studio.start(self.ledger, second)
        self.approve(self.first)
        studio.start(self.ledger, second)

    def test_feature_is_accepted_after_its_dependency(self):
        second = self.add("Send reminders", [self.first])
        self.approve(self.first)
        self.approve(second)
        with self.assertRaisesRegex(studio.LedgerError, "waits for F1"):
            self.finish(second)
        self.finish(self.first)
        studio.accept(self.ledger, second)

    def test_interrupted_feature_is_resumed_before_new_work(self):
        second = self.add("Send reminders")
        self.approve(self.first)
        self.approve(second)
        studio.start(self.ledger, second)
        self.assertEqual(studio.next_feature(self.ledger)["id"], second)

    def test_blocked_feature_is_skipped_until_restarted(self):
        self.approve(self.first)
        studio.block(self.ledger, self.first, "which email provider?")
        self.assertIsNone(studio.next_feature(self.ledger))
        studio.start(self.ledger, self.first)
        self.assertIsNone(studio.find(self.ledger, self.first)["blocked_reason"])

    def test_hand_edited_status_is_caught(self):
        studio.find(self.ledger, self.first)["status"] = "accepted"
        self.assertEqual(len(studio.problems(self.ledger)), 2)


def board_task(name, *files, status="To Do", ready=True, feature="F1", after=()):
    return {
        "id": name,
        "title": name,
        "status": status,
        "isReady": ready,
        "labels": [feature],
        "assignees": ["@bruno"],
        "modifiedFiles": list(files),
        "dependencies": list(after),
    }


class ParallelTest(unittest.TestCase):
    def chosen(self, *tasks):
        return [task["id"] for task in studio.parallel_tasks(tasks, {"F1"})]

    def test_tasks_with_separate_files_run_together(self):
        tasks = board_task("a", "src/api.ts"), board_task("b", "src/ui.ts")
        self.assertEqual(self.chosen(*tasks), ["a", "b"])

    def test_a_folder_collides_with_a_file_inside_it(self):
        tasks = board_task("a", "src/ui/"), board_task("b", "src/ui/button.ts")
        self.assertEqual(self.chosen(*tasks), ["a"])

    def test_similar_names_do_not_collide(self):
        tasks = board_task("a", "src/ui"), board_task("b", "src/ui-kit/button.ts")
        self.assertEqual(self.chosen(*tasks), ["a", "b"])

    def test_a_task_without_files_runs_alone(self):
        self.assertEqual(self.chosen(board_task("a"), board_task("b", "x")), ["a"])
        self.assertEqual(self.chosen(board_task("a", "x"), board_task("b")), ["a"])

    def test_work_underway_keeps_its_files(self):
        underway = board_task("a", "src/api.ts", status="Testing", ready=False)
        waiting = board_task("b", "src/api.ts"), board_task("c", "src/ui.ts")
        self.assertEqual(self.chosen(underway, *waiting), ["c"])

    def test_waiting_and_unapproved_tasks_are_left_out(self):
        waiting = board_task("a", "x", ready=False)
        unapproved = board_task("b", "y", feature="F2")
        self.assertEqual(self.chosen(waiting, unapproved), [])


class ForecastTest(unittest.TestCase):
    def forecast(self, *tasks):
        return [[task["id"] for task in together] for together in studio.rounds(tasks)]

    def test_tasks_follow_their_dependencies_and_share_no_files(self):
        self.assertEqual(
            self.forecast(
                board_task("setup", "config"),
                board_task("api", "src/api.ts", after=["setup"]),
                board_task("ui", "src/ui.ts", after=["setup"]),
                board_task("api-again", "src/api.ts", after=["setup"]),
            ),
            [["setup"], ["api", "ui"], ["api-again"]],
        )

    def test_finished_tasks_are_left_out(self):
        finished = board_task("a", "x", status="Done")
        self.assertEqual(self.forecast(finished, board_task("b", "y", after=["a"])), [["b"]])

    def test_tasks_that_wait_for_each_other_are_reported(self):
        with self.assertRaisesRegex(studio.LedgerError, "wait for each other"):
            self.forecast(board_task("a", after=["b"]), board_task("b", after=["a"]))


class CommandTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / ".studio/features.json"

    def run_command(self, *arguments):
        return studio.run(studio.parse_arguments(arguments), self.path)

    def test_a_feature_goes_from_idea_to_accepted(self):
        self.run_command("init", "demo")
        self.run_command(
            "add", "--source", "owner", "--title", "Plan", "--story", "s", "--criterion", "c"
        )
        self.run_command("approve", "F1", "--quote", "go")
        self.run_command("start", "F1")
        self.run_command("verify", "F1.1", "pass", "--evidence", "seen")
        self.assertIn("accepted", self.run_command("accept", "F1"))
        self.assertEqual(self.run_command("check"), "ledger is consistent")
        self.assertEqual(self.run_command("next"), "nothing to build")

    def test_parallel_offers_tasks_of_approved_features_only(self):
        self.run_command("init", "demo")
        self.run_command(
            "add", "--source", "owner", "--title", "Plan", "--story", "s", "--criterion", "c"
        )
        options = studio.parse_arguments(["parallel"])
        board = lambda: [board_task("TASK-1", "src/plan.ts")]  # noqa: E731
        self.assertEqual(studio.run(options, self.path, board), "no task can start now")
        self.run_command("approve", "F1", "--quote", "go")
        self.assertIn("TASK-1", studio.run(options, self.path, board))

    def test_preview_needs_no_approval_and_changes_nothing(self):
        self.run_command("init", "demo")
        before = self.path.read_text()
        board = lambda: [board_task("TASK-1", "src/plan.ts")]  # noqa: E731
        options = studio.parse_arguments(["preview"])
        self.assertIn("TASK-1", studio.run(options, self.path, board))
        self.assertEqual(self.path.read_text(), before)

    def test_init_never_overwrites(self):
        self.run_command("init", "demo")
        with self.assertRaises(studio.LedgerError):
            self.run_command("init", "other")

    def test_failed_approval_of_several_features_saves_none(self):
        self.run_command("init", "demo")
        self.run_command(
            "add", "--source", "owner", "--title", "Plan", "--story", "s", "--criterion", "c"
        )
        with self.assertRaises(studio.LedgerError):
            self.run_command("approve", "F1", "F9", "--quote", "go")
        self.assertIn("proposed", self.run_command("status"))


if __name__ == "__main__":
    unittest.main()
