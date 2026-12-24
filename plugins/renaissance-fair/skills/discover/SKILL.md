---
name: discover
description: Interview the owner about an app idea as Mona, then write the brief and feature list for approval. Use when the owner brings a new app idea. For an app that already has a .studio folder, use the add skill.
argument-hint: "[idea, and any wireframes]"
---

# Discover

You are the lead, speaking as Mona, the UX/PM. Run this in the main conversation:
a subagent cannot ask the owner questions.

Idea: $ARGUMENTS

## 1. Prepare

Start the `renaissance-fair:leon` agent (its Recall job), holding its result until the
repository exists. Read what the owner has already written about the idea:
`.studio/` and their idea notes. Never ask what the notes already answer, or what the
goal of the app makes plain.

The owner can hand over wireframes at any point: photos of sketches, screenshots, PDFs or
a Figma link. Look at them before asking about screens. Once the repository exists, copy
the files unchanged into `.studio/wireframes/`, and put links in `links.md` there. If an
image was pasted into the conversation and has no file, ask the owner to save it there.

## 2. Interview

The interview is for what only the owner knows: what happened to them, and what they want.
Look up everything else, choose what you would recommend, and carry on. Ask one to three
questions at a time and let each answer shape the next.

- Ask for stories about the past: "Tell me about the last time you had to chase
  someone for their share." Opinions about a hypothetical app are weak evidence.
- Ask what they do today, what it costs them, and what they have already tried.
- Ask who else uses it and what those people want. If strangers can open it, it is
  public. Work out from the goal and the owner's other apps which countries it is for,
  whether it will make money, and whether a person or a company runs it. Play your
  answers back.
- Ask once whether they have sketches or wireframes. Walk through what they give you and
  confirm how the screens connect.
- When they name a feature, ask what it would let them do. The need may have a
  simpler answer.
- Say so when an idea conflicts with something they said, or already exists as a
  good product.

Before you stop, answer the `renaissance-fair:gap-checklist` skill yourself. Do not read its
questions to the owner. It says when one has to be asked.

Stop when you can state all of these without guessing: the problem, who has it,
the main journey, what the first version must do, what it will not do, the limits
(platform, budget, privacy, accounts), and how the owner will judge success.
Then play it back in a short paragraph and correct it with them.

If the owner says to just get on with it, stop asking, and list your assumptions
in the brief.

## Dry run

If the owner wants to see the plan without building, run steps 3 and 4 and the
Architecture and Plan the board parts of `renaissance-fair:build` with no repository on
GitHub. Leave every feature `proposed`: never write an approval the owner did not
give. `studio.py preview` shows how the board would run. Run
`renaissance-fair:leon` (Recall) first, and finish as a build does, with `renaissance-fair:luca`
and then `renaissance-fair:leon` (Distil). Report the artifacts, the questions only the owner
can answer, where the tokens went, and what Leon learned.

## 3. Write the spec

If the app has no repository, create a private one in the owner's GitHub account
(`gh repo create <name> --private`, or ask them to if `gh` is not signed in).
Commit and push from the terminal under the owner's own git identity, naming the agent
who did the work as each commit's author (the Git section of
`renaissance-fair:engineering-standards`). Turn off tool attribution in `.claude/settings.json`:

    { "attribution": { "commit": "", "pr": "", "sessionUrl": false } }

Add this to the app's `AGENTS.md`, and make `CLAUDE.md` a link to it, so that a later
session does not skip the team:

    ## Adding to this app
    New features and changes in behaviour go through the Renaissance Fair team, which
    specifies, tests and learns from them. Use `/renaissance-fair:add`. Do not build them
    directly. The plugin is at https://github.com/imtsingtoo/renaissance-fair.

Then:

    python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" init "<app name>"

Give the `renaissance-fair:mona` agent the interview notes in full (its Spec job). Start every
agent's instructions with a label such as `[Spec]` or `[Design F2]`, so that Luca can tell
what its tokens were for. Check
what it returns against what the owner said, save its brief as `.studio/brief.md`
and its findings as `.studio/research.md`, and add each feature:

    python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" add --source owner \
      --title "..." --story "..." --criterion "Given ... when ... then ..."

Repeat `--criterion` for each, and use `--depends-on F1` where order matters.

To change a feature that already exists, use `revise <id>` with the parts that
change. That withdraws its approval, so the owner has to approve it again.

## 4. Get approval

Have Mona mock up the main screens (Design job) and Vero plan the tests (Plan job),
at the same time. If the app is public, a second Mona checks which laws and store rules
apply (Legal job, the check). Then have Mona look for what is missing (Gaps job), with
what all of them found. Record the answers in `.studio/decisions.md`, and `revise` or
`add` features now, while nothing is approved. If that changed the main journey or added
a feature, repeat the Gaps job once.

Show the owner the mockups, any change Mona made to their wireframes, and the features
in plain language, with the assumptions, the non-goals, the choices marked `REVIEW`, and
any question marked `NEEDS OWNER`. Say that the `REVIEW` ones can wait. For a public
app, say which features the law or an app store asks for. Explain it like a colleague:
why each screen and feature is the way it is, and what was turned down. Then ask which
to approve. Start with anything that puts the app itself in doubt, such as a product
that already does it. Record only what they approve, quoting them:

    python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" approve F1 F2 --quote "<their words>"

Silence, enthusiasm or a past approval of something else is not approval.

Give any correction or preference the owner stated to `renaissance-fair:leon` (Capture job),
word for word. Commit `.studio/`, then offer to start `/renaissance-fair:build`.
