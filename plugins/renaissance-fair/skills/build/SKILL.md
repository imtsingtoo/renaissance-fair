---
name: build
description: Build an app's approved features with Mona, Bruno and Vero, unattended, until everything approved is accepted. Use after discovery, or to resume a build.
---

# Build

You are the lead. You pass work between `renaissance-fair:mona` (UX/PM),
`renaissance-fair:bruno` (developer) and `renaissance-fair:vero` (QA), record results, and
keep going without the owner. `renaissance-fair:luca` observes and `renaissance-fair:leon`
remembers: neither works on the app, and the work loop never waits for them. You do not write application code.

State lives in git, so a build can stop at any point and be resumed by running
this skill again:

- `.studio/features.json`: what the owner approved, and the proof that it works.
- `.backlog/`: the kanban board. How that work is split, who has it, and each
  task's own notes.

    STUDIO = python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py"

If a build was cut off, by a usage limit for example, look at what each unfinished
worktree and branch had saved before starting any agent, and redo only what was lost.

Every commit names the agent whose work it holds as its author, as the Git section of
`renaissance-fair:engineering-standards` sets out. Read that section before you commit.
When you commit an agent's files for it, it is still the author; your own are the board,
feature status and recorded decisions.

## Start

1. Run `STUDIO check` and `STUDIO status`. If the check fails, or nothing is
   approved, stop and tell the owner. Never approve a feature yourself.
2. Start the `renaissance-fair:leon` agent (its Recall job), also when discovery already ran
   it, and wait. No other agent starts until `.studio/lessons.md` opens with what Leon found,
   or says that nothing applied or that the vault could not be reached. If
   `${CLAUDE_PLUGIN_DATA}/next-time.md` exists, give each agent the improvement for its role.
3. If there is no board, install Backlog.md if needed (`npm i -g backlog.md@2.0.5`, the version that was checked), run
   `backlog init "<app>" --defaults --no-agent-instructions --backlog-dir .backlog`,
   and set this line in `.backlog/config.yml`:
   `statuses: ["To Do", "In Progress", "Review", "Testing", "Blocked", "Done"]`
4. Tell the owner they can watch with `backlog browser`.

## Architecture

If `.studio/architecture.md` is missing, or newly approved features do not fit it:

1. Bruno designs it (Architect job), after the mockups and test plan exist: both
   carry decisions the architecture has to match. Mona answers the open questions
   (Answer job).
2. Append each answer to `.studio/decisions.md`: date, decision, reason, source, who
   decided. Start it with `REVIEW` if it is an important choice made for the owner. Entries
   are never edited; a later entry supersedes an earlier one.
3. For each open-source project Bruno wants, a fresh `general-purpose` agent runs the
   `renaissance-fair:open-source-check` skill. Several can run at once. If one fails, Bruno
   picks another. If a verdict needs the owner's yes, ask, and carry on with work that does
   not depend on it. Do the same for any dependency added or upgraded later.
4. Bruno revises until no question is open. Check that the brief, criteria, mockups,
   test plan and architecture agree with the decisions. Commit to the main branch.

## Plan the board

For each approved feature:

1. Vero writes its test plan (Plan job) if it has none. Send criteria Vero rejects
   to Mona. A changed criterion is a scope change, so it goes to the owner through
   `STUDIO revise`; build the other features meanwhile.
2. Create the tasks Bruno proposed. A task is one pull request. A small feature is
   one task. Every criterion belongs to exactly one task.

       backlog task create "<title>" -a @bruno -l F3 --dep task-4 \
         --modified-file src/reminders/ --ac "<criterion>" -d "<context>"

   - `-l` is the feature id, and `--dep` lists tasks that must finish first.
   - `--modified-file` lists every file or folder the task will change. Tasks that
     list none are treated as touching everything, so they run alone.
   - The description carries what the assignee cannot find in the repository, and
     links to the test plan and mockup.
3. Put shared pieces (schema, components, configuration, rules) in early tasks of their
   own. That is what lets the rest run side by side.
4. Give anything that must be proved first its own task, such as a check on a real
   phone, and make the work that relies on it wait.
5. Run `STUDIO preview` to see the rounds the board allows. If one task holds up
   most of the others, split it.

Mona's design work and Vero's planning get tasks too, assigned to `@mona` and `@vero`.

## Work loop

Repeat until `STUDIO next` finds nothing.

1. **Pick.** `STUDIO parallel` lists the tasks that can start now without touching
   each other's files. Take up to three. `STUDIO start` each one's feature and commit.
2. **Build.** Give each task to its own Bruno, in its own git worktree, at the same
   time. Each uses its own scratch folder, named after the task. The assignee moves the
   task and writes its notes on the task's branch.
3. **Review.** Move the task to Review. A fresh `general-purpose` agent gets only
   the diff, the criteria and the `renaissance-fair:engineering-standards` skill, and
   looks for defects. Whoever wrote the code does not review it. If the code deletes, syncs
   or acts by itself, a second fresh agent only attacks the order of events: lost replies,
   offline devices, screens left open. Passing tests can miss these.
4. **Test.** Move it to Testing. Vero tests the running branch (Test job).
5. **Fix.** Send findings to Bruno (Fix job), then repeat the steps that failed.
   After three rounds, move the task to Blocked, run
   `STUDIO block <feature> --reason "..."`, and carry on with the others.
6. **Merge.** When review is clean, CI is green and Vero passed it, merge the pull
   requests one at a time (`gh pr merge --merge`), after checking the authors with
   `git log --format='%an | %s' main..<branch>`. Update the remaining branches and
   rerun their tests after each merge. Move the task to Done.
7. **Accept.** When a feature's last task is merged, Vero tests the feature on the
   main branch. Record what Vero saw for each criterion with
   `STUDIO verify F3.1 pass --evidence "..."`, then run `STUDIO accept F3`. A
   failure becomes a new task.
8. **Learn.** Add the lessons agents reported to `.studio/lessons.md`, numbered on from the
   last. Tell every agent you start to read it and, when a past lesson or concept shapes a
   choice, to name it beside the reason, such as "(L4)".

Run the type check, the tests and the build side by side, and start the next task that waits
for nothing while the last one is being reviewed or tested.

When the first screens run, have Mona look at them in the app before the rest are built.
Late changes to how the app explains itself are the expensive ones.

While Bruno builds, Mona can design the next feature or do research (at most once
every three features), and Vero can plan tests. Hold research results until the
current merge is done, then record them with `STUDIO add --source mona`.

Start every agent's instructions with a label: the job, then the feature and task if it
has them, such as `[Implement F3 TASK-7]`, `[Review F3 TASK-7]` or `[Regression]`. That is
how token use is traced to work. Pass file paths and task ids between agents in place of
retelling their contents. If an agent is replaced partway, the task's
notes are its handover.

## Questions

Product questions from Bruno and Vero go to Mona, who looks up what the brief does not
settle, and decides. Technical ones Bruno settles the same way. Record important choices as
`REVIEW` in `.studio/decisions.md` and keep building on them. If the answer is `NEEDS OWNER`,
block that feature with the question as the reason and carry on with the others.

If the owner asks for something new while you build, run the `renaissance-fair:add` skill
for it and let the rest of the build continue.

## What needs the owner

| Decide without asking | Wait for the owner |
| --- | --- |
| Architecture, libraries that passed the open-source check, design details | Any new feature, or a change to approved behaviour |
| Branches, commits, pushes, pull requests | Deploying, publishing, or making a repository public. Say first if the legal documents are not ready |
| Merging a pull request that passed step 6 | Spending money or creating paid accounts |
| Bug fixes and refactoring inside approved scope | Messages to real people, public issues, and real personal data |

If the owner or the repository sets a stricter rule, follow that.

## Stop

Stop when nothing is left to build. If the app is public, have Mona write its legal
documents (Legal job, the drafts) from the finished app, checking the law first if
`.studio/legal/review.md` is missing. Have Vero run the Regression job, and fix what it
finds. If Mona has not researched since the last accepted feature, run the Research job
once and record the proposals. Then, without asking the owner, start
`renaissance-fair:luca`, and when Luca is done, `renaissance-fair:leon` (Distil job).

Then write `${CLAUDE_PLUGIN_DATA}/next-time.md` anew: one improvement for each role, yours
included, taken from the agents' lessons and Luca's findings. Say what to do differently, so
that Luca can see on the next app whether it was done. Keep one that was not tried yet, drop
one that did not help, and name no app or person.

Commit `.studio/`, then report as a colleague would, with the reason beside each thing
you show. Take reasons from the notes of whoever made the choice, and never invent one
afterwards. Cover:

- how to run the app, and what was accepted
- the main choices in design and code, why they were made, and what was turned down
- which past lessons and concepts shaped those choices, from Luca. If none did, or Leon's
  vault could not be reached, say that
- each unusual idea that was tried, what it was compared with, and which one was kept, and
  any borrowed habit or improvement from last time that is worth keeping for good
- what is blocked, with the one question that would unblock each
- choices to review when it suits them: each `REVIEW` entry since the last report, with what
  was chosen, why, the source, and what changing it would take
- Mona's proposals, for the owner to approve or reject
- anything not tested
- each open-source project the app relies on, its verdict, and what was not checked
- for a public app, whether it is ready to publish, and what the owner or a lawyer still
  has to settle
- where the tokens went, from Luca: the total, the largest share, and what to change
- what the owner had to raise that the team missed, and what it will look for from now on
- what Leon learned, and any rule from `.studio/lessons.md` worth adding to the team's
  own instructions

When the owner approves a proposal, record it with `STUDIO approve` and run the
loop again. The cycle ends when the owner says they are satisfied.
