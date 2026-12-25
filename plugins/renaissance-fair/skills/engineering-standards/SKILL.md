---
name: engineering-standards
description: Engineering standards for design, readable code, tests, reuse, commits and pull requests. Use when writing or reviewing application code.
---

# Engineering standards

The repository's own conventions win over this file where they differ.

## Design

- Solve the problem in front of you. Add an abstraction when a second real use
  exists, not when you can imagine one.
- Judge a design by how little someone must read to change it safely.
- Keep decisions apart from effects: rules in pure functions, with network, disk
  and clock at the edges, passed in. This is what makes code testable.
- Dependencies point inward. Domain code does not import the framework.
- Make invalid states unrepresentable where the type system allows it. Validate
  outside data once, at the boundary.
- For anything that runs on a schedule or can be retried, decide what happens when
  it runs twice, when two runs overlap, and when it stops between acting and
  recording. If you cannot tell whether a message went out, flag it for a person
  instead of sending it again.
- If something changes at a set moment, such as a new week's page, work it out on each
  request. A timed cache can still give the first visitor after the change
  [the old page](https://nextjs.org/docs/app/guides/incremental-static-regeneration).
- Before deleting or replacing a record, take its lock and then read it again. A guard in one
  tab's memory does not protect storage that other tabs and devices share. A lock that can
  expire is [not enough either](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html):
  a paused program wakes up and writes anyway. Let the storage refuse a write whose version is
  out of date.
- Let the database hand out numbers, and accept gaps. A count repeats a number after a
  deletion, and "highest plus one" does when two run at once.
- Copy amounts and terms into the record when they take effect, so that later edits
  cannot change the past.
- Count repeating dates from the first one, never from the previous one: 31 January,
  28 February, 31 March. "Three days before" is calendar days, not 72 hours.
- Keep money in whole cents, and say who gets the remainder.
- Consider performance in the design (queries per screen, payload size, work per
  frame). Leave micro-optimisation until a measurement asks for it.

## Readability

- Names say what a thing is for. If a good name is hard to find, the thing is
  probably doing two jobs.
- One level of abstraction per function. Return early instead of nesting.
- Prefer plain code to clever code, and deleting to adding.
- Handle an error where something useful can be done about it. Never swallow one.
- Use the language's standard formatter and strictest practical linter and type
  settings, and run them in CI.

## Comments

Write a comment only for what the code cannot say: why this approach, an outside
constraint, a workaround with a link. If a comment explains what the code does,
rewrite the code and drop the comment. No commented-out code, change history or
section banners. When you change code, update or remove the comments beside it.

## Tests

- Every acceptance criterion has at least one automated test at the lowest level
  that proves it. Logic gets unit tests; each main journey gets one end-to-end test.
- Test behaviour through public interfaces, so a refactor does not break the tests.
- A bug fix starts with a test that fails.
- Check that a new test can fail: break the code and watch it. Remove each protection too,
  one at a time, and test each trigger alone.
- Test that a failed check stops the build, not only that the check finds the problem.
- Block outside calls while tests run, so that a test never reaches a real service.
- Fake only what you do not own or cannot control: network, clock, randomness. Put an outside
  service behind a small module of your own, and fake that. A fake
  [keeps the old behaviour](https://testing.googleblog.com/2020/07/testing-on-toilet-dont-mock-types-you.html)
  when the service changes, so test the module against the real one, apart from the other
  tests.
- No sleeps, shared state or order dependence. Fix a flaky test or its cause. A test that
  has to see a brief state holds it until it has been seen.
- Try the rules on the complete data before trusting them. A sample hides the odd records.
- Before calling a build green, run every check in a fresh clone. Your own folder can hold
  files that the repository lacks.

## Reuse

1. In the first app, keep reusable parts in their own folder with no imports from
   the app, and publish nothing.
2. When a second app needs one, move it to the shared library repository with its
   tests, a short README and a version, and switch both apps to it.
3. Pin versions. Breaking changes get a major version and a changelog entry.

A little duplication is cheaper than the wrong shared abstraction.

## Git

- The author of a commit is the agent whose work it holds, so the history shows who
  did what. The email and the committer stay the owner's, so the work counts as theirs
  on GitHub. Name the agent on each commit, and start the subject with its short name:

      git commit --author="Agent Bruno (Developer) <$(git config user.email)>" \
        -m "Bruno: Send reminders the day before"

  | Author | Subject starts | Work |
  | --- | --- | --- |
  | `Agent Mona (UX/PM)` | `Mona:` | Brief, criteria, mockups, research, legal drafts |
  | `Agent Bruno (Developer)` | `Bruno:` | Architecture, code and its tests |
  | `Agent Vero (QA/Tester)` | `Vero:` | Test plans, test runs, defects |
  | `Agent Luca (Observer)` | `Luca:` | Token reports |
  | `Agent Leon (Memory)` | `Leon:` | Lessons |
  | `Agent Lead (Coordinator)` | `Lead:` | The board, feature status, recorded decisions |

  The subject needs the name because GitHub shows the account an email belongs to in
  place of the author's name. `git log` shows both.
- Read the email from git as above. Never type it into a file, and never change git's
  settings. Push from the terminal with plain `git push`.
- One agent's work per commit. If two agents changed files, make two commits. Whoever
  types the command, the author is the one who did the work. Amending keeps the old
  author, so add a new commit to another agent's work.
- Merge pull requests with a merge commit. Squashing puts everything under one name.
- Leave the owner's own commits, and everything already in the history, as they are.
- After the name, the message describes the change. Add no co-author trailer,
  "generated with" line or session link, even where a tool's default is to add one.
- One branch per task: `feat/task-12-send-reminders`, `fix/...`.
- One idea per commit, tests green. The subject is an imperative of about 50
  characters; the body says why.
- One self-contained change per pull request, tests included. Around 100 changed
  lines is comfortable and 1,000 is usually too many. Split refactoring from
  behaviour changes.
- The description covers what, why, how it was verified, and screenshots for
  visible changes. Follow the repository's template if it has one.

## Security basics

Secrets stay in the environment. Parameterise queries, escape output, check
permission on the server for every request, collect the least personal data that
works. Add a dependency only after the `renaissance-fair:open-source-check` skill clears
that version, and pin it. A pinned version [keeps its known holes
too](https://arxiv.org/abs/2502.06662), so look for security updates before each release.

Write a check on input as what is allowed, not as a list of what is forbidden. Forbidden
lists have gaps.

Serve fonts, scripts and images from the app itself. A page that loads them from another
site tells that site each visitor's IP address, which style tools and templates often do
without saying so.

## Reviewing

Review in this order: does the design fit, does it do what the criteria say, is
anything more complex than it needs to be, would the tests catch a break, are the
names clear. A new or upgraded dependency without a verdict in `.studio/open-source/` is
a defect. Report real problems with a file, a line and a consequence. Label
matters of taste as optional.

## Sources

[Google: what to look for in a review](https://google.github.io/eng-practices/review/reviewer/looking-for.html) ·
[Google: small changes](https://google.github.io/eng-practices/review/developer/small-cls.html) ·
[Game Programming Patterns: architecture and performance](https://gameprogrammingpatterns.com/architecture-performance-and-games.html) ·
[Netflix: full cycle developers](https://www.infoq.com/news/2018/06/netflix-full-cycle-developers/)
