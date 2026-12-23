#!/usr/bin/env python3
"""Renaissance Fair's feature ledger, and a planner for board tasks that can run together."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path, PurePosixPath

LEDGER = Path(".studio/features.json")
STATUSES = ("proposed", "approved", "building", "blocked", "accepted")
CLEARED = ("approved", "building", "accepted")
SOURCES = ("owner", "mona")
UNDERWAY = ("In Progress", "Review", "Testing")
FINISHED = "Done"
BOARD_COMMAND = ("backlog", "task", "list", "--json")


class LedgerError(Exception):
    pass


def new_ledger(app):
    return {"app": app, "features": []}


def find(ledger, feature_id):
    for feature in ledger["features"]:
        if feature["id"] == feature_id:
            return feature
    raise LedgerError(f"no feature {feature_id}")


def scope_digest(feature):
    scope = [
        feature["title"],
        feature["story"],
        feature["depends_on"],
        [criterion["text"] for criterion in feature["criteria"]],
    ]
    return hashlib.sha256(json.dumps(scope).encode()).hexdigest()


def build_criteria(feature_id, texts):
    return [
        {"id": f"{feature_id}.{number}", "text": text, "result": None, "evidence": None}
        for number, text in enumerate(texts, start=1)
    ]


def add(ledger, title, story, criteria, source, depends_on=()):
    if not criteria:
        raise LedgerError("a feature needs at least one acceptance criterion")
    for dependency in depends_on:
        find(ledger, dependency)
    feature_id = f"F{len(ledger['features']) + 1}"
    ledger["features"].append(
        {
            "id": feature_id,
            "title": title,
            "story": story,
            "source": source,
            "depends_on": list(depends_on),
            "status": "proposed",
            "approval": None,
            "blocked_reason": None,
            "criteria": build_criteria(feature_id, criteria),
        }
    )
    return feature_id


def revise(ledger, feature_id, title=None, story=None, criteria=None):
    """Change a feature's scope, which always withdraws its approval."""
    feature = find(ledger, feature_id)
    feature["title"] = title or feature["title"]
    feature["story"] = story or feature["story"]
    texts = criteria or [criterion["text"] for criterion in feature["criteria"]]
    feature["criteria"] = build_criteria(feature_id, texts)
    feature.update(status="proposed", approval=None, blocked_reason=None)


def approve(ledger, feature_id, quote, on):
    feature = require_status(ledger, feature_id, "proposed")
    if not quote.strip():
        raise LedgerError("approval must quote the owner")
    feature["approval"] = {"quote": quote, "on": on, "scope": scope_digest(feature)}
    feature["status"] = "approved"


def start(ledger, feature_id):
    feature = require_status(ledger, feature_id, "approved", "building", "blocked")
    require_dependencies(ledger, feature, CLEARED)
    feature.update(status="building", blocked_reason=None)


def block(ledger, feature_id, reason):
    feature = require_status(ledger, feature_id, "approved", "building")
    feature.update(status="blocked", blocked_reason=reason)


def verify(ledger, criterion_id, result, evidence):
    feature = require_status(ledger, criterion_id.partition(".")[0], "building")
    if not evidence.strip():
        raise LedgerError("a result needs evidence")
    for criterion in feature["criteria"]:
        if criterion["id"] == criterion_id:
            criterion.update(result=result, evidence=evidence)
            return
    raise LedgerError(f"no criterion {criterion_id}")


def accept(ledger, feature_id):
    feature = require_status(ledger, feature_id, "building")
    unproven = unproven_criteria(feature)
    if unproven:
        raise LedgerError(f"not passed: {', '.join(unproven)}")
    require_dependencies(ledger, feature, ("accepted",))
    feature["status"] = "accepted"


def next_feature(ledger):
    for status in ("building", "approved"):
        for feature in ledger["features"]:
            if feature["status"] == status and not waiting_on(ledger, feature, CLEARED):
                return feature
    return None


def require_status(ledger, feature_id, *allowed):
    feature = find(ledger, feature_id)
    if feature["status"] not in allowed:
        raise LedgerError(
            f"{feature_id} is {feature['status']}, expected {' or '.join(allowed)}"
        )
    if feature["approval"] and feature["approval"]["scope"] != scope_digest(feature):
        raise LedgerError(f"{feature_id} changed after approval; use revise")
    return feature


def waiting_on(ledger, feature, sufficient):
    return [
        dependency
        for dependency in feature["depends_on"]
        if find(ledger, dependency)["status"] not in sufficient
    ]


def require_dependencies(ledger, feature, sufficient):
    waiting = waiting_on(ledger, feature, sufficient)
    if waiting:
        raise LedgerError(f"{feature['id']} waits for {', '.join(waiting)}")


def unproven_criteria(feature):
    return [
        criterion["id"] for criterion in feature["criteria"] if criterion["result"] != "pass"
    ]


def problems(ledger):
    found = []
    for feature in ledger["features"]:
        name, status, approval = feature["id"], feature["status"], feature["approval"]
        if status not in STATUSES:
            found.append(f"{name}: unknown status {status}")
        if status != "proposed" and not approval:
            found.append(f"{name}: {status} without the owner's approval")
        if approval and approval["scope"] != scope_digest(feature):
            found.append(f"{name}: scope changed after approval")
        if status == "accepted" and unproven_criteria(feature):
            found.append(f"{name}: accepted with unproven criteria")
    return found


def paths_overlap(first, second):
    one, other = PurePosixPath(first), PurePosixPath(second)
    return one == other or one in other.parents or other in one.parents


def tasks_collide(first, second):
    """A task that lists no files might touch any, so it collides with everything."""
    if not first["modifiedFiles"] or not second["modifiedFiles"]:
        return True
    return any(
        paths_overlap(one, other)
        for one in first["modifiedFiles"]
        for other in second["modifiedFiles"]
    )


def without_collisions(candidates, underway=()):
    """Keep candidates, in board order, that touch no file another kept task touches."""
    kept = []
    for task in candidates:
        if not any(tasks_collide(task, other) for other in [*underway, *kept]):
            kept.append(task)
    return kept


def parallel_tasks(tasks, buildable):
    underway = [task for task in tasks if task["status"] in UNDERWAY]
    ready = [
        task for task in tasks if task["isReady"] and buildable.intersection(task["labels"])
    ]
    return without_collisions(ready, underway)


def rounds(tasks):
    """Forecast which unfinished tasks could run together if every feature were approved."""
    remaining = [task for task in tasks if task["status"] != FINISHED]
    forecast = []
    while remaining:
        unfinished = {task["id"] for task in remaining}
        ready = [task for task in remaining if unfinished.isdisjoint(task["dependencies"])]
        if not ready:
            raise LedgerError(f"tasks wait for each other: {', '.join(sorted(unfinished))}")
        together = without_collisions(ready)
        forecast.append(together)
        remaining = [task for task in remaining if task not in together]
    return forecast


def buildable_features(ledger):
    return {
        feature["id"]
        for feature in ledger["features"]
        if feature["status"] in ("approved", "building")
        and not waiting_on(ledger, feature, CLEARED)
    }


def read_board():
    try:
        listing = subprocess.run(BOARD_COMMAND, capture_output=True, text=True, check=True)
    except FileNotFoundError:
        raise LedgerError("Backlog.md is not installed; run npm i -g backlog.md") from None
    except subprocess.CalledProcessError as error:
        raise LedgerError(f"could not read the board: {error.stderr.strip()}") from None
    return json.loads(listing.stdout)["tasks"]


def describe_task(task):
    files = ", ".join(task["modifiedFiles"]) or "any file, so runs alone"
    return f"{task['id']:<9} {' '.join(task['assignees'])}  {task['title']}  ({files})"


def describe_rounds(forecast):
    return "\n".join(
        f"Round {number}\n" + "\n".join(f"  {describe_task(task)}" for task in together)
        for number, together in enumerate(forecast, start=1)
    )


def describe(feature):
    passed = len(feature["criteria"]) - len(unproven_criteria(feature))
    line = (
        f"{feature['id']:<4} {feature['status']:<9} "
        f"{passed}/{len(feature['criteria'])}  {feature['title']}"
    )
    if feature["blocked_reason"]:
        line += f"  [{feature['blocked_reason']}]"
    return line


def load(path):
    if not path.exists():
        raise LedgerError(f"{path} not found; run init in the app's root folder")
    return json.loads(path.read_text(encoding="utf-8"))


def save(ledger, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(
        json.dumps(ledger, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    os.replace(temporary, path)


def parse_arguments(arguments):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("init").add_argument("app")
    for name in ("status", "check", "next", "parallel", "preview"):
        commands.add_parser(name)
    for name in ("start", "accept"):
        commands.add_parser(name).add_argument("id")

    adding = commands.add_parser("add")
    adding.add_argument("--title", required=True)
    adding.add_argument("--story", required=True)
    adding.add_argument("--criterion", action="append", required=True)
    adding.add_argument("--source", choices=SOURCES, required=True)
    adding.add_argument("--depends-on", nargs="*", default=[])

    revising = commands.add_parser("revise")
    revising.add_argument("id")
    revising.add_argument("--title")
    revising.add_argument("--story")
    revising.add_argument("--criterion", action="append")

    approving = commands.add_parser("approve")
    approving.add_argument("ids", nargs="+")
    approving.add_argument("--quote", required=True)

    blocking = commands.add_parser("block")
    blocking.add_argument("id")
    blocking.add_argument("--reason", required=True)

    verifying = commands.add_parser("verify")
    verifying.add_argument("id")
    verifying.add_argument("result", choices=("pass", "fail"))
    verifying.add_argument("--evidence", required=True)

    return parser.parse_args(arguments)


def run(options, path=LEDGER, board=read_board):
    if options.command == "init":
        if path.exists():
            raise LedgerError(f"{path} already exists")
        save(new_ledger(options.app), path)
        return f"created {path}"

    ledger = load(path)

    if options.command == "status":
        return "\n".join(map(describe, ledger["features"])) or "no features yet"
    if options.command == "check":
        found = problems(ledger)
        if found:
            raise LedgerError("\n".join(found))
        return "ledger is consistent"
    if options.command == "next":
        feature = next_feature(ledger)
        return json.dumps(feature, indent=2, ensure_ascii=False) if feature else "nothing to build"
    if options.command == "parallel":
        tasks = parallel_tasks(board(), buildable_features(ledger))
        return "\n".join(map(describe_task, tasks)) or "no task can start now"
    if options.command == "preview":
        return describe_rounds(rounds(board())) or "no unfinished tasks"

    message = change(ledger, options)
    save(ledger, path)
    return message


def change(ledger, options):
    match options.command:
        case "add":
            return add(
                ledger,
                options.title,
                options.story,
                options.criterion,
                options.source,
                options.depends_on,
            )
        case "revise":
            revise(ledger, options.id, options.title, options.story, options.criterion)
        case "approve":
            for feature_id in options.ids:
                approve(ledger, feature_id, options.quote, date.today().isoformat())
            return f"approved {' '.join(options.ids)}"
        case "start":
            start(ledger, options.id)
        case "block":
            block(ledger, options.id, options.reason)
        case "verify":
            verify(ledger, options.id, options.result, options.evidence)
        case "accept":
            accept(ledger, options.id)
    return describe(find(ledger, options.id.partition(".")[0]))


def main():
    try:
        print(run(parse_arguments(sys.argv[1:])))
    except LedgerError as error:
        sys.exit(f"studio: {error}")


if __name__ == "__main__":
    main()
