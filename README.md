# agents

Personal agent teams, one plugin per team.

## App Studio

| Agent | Role |
| --- | --- |
| **Mona** | UX/PM. Interviews you, writes acceptance criteria, mocks up screens, researches what is next. |
| **Bruno** | Developer. Designs the architecture and builds approved features on branches, with tests and pull requests. Several copies can work side by side. |
| **Vero** | QA. Plans tests before a feature is built, then tests the running app against every criterion. Never changes the code. |
| **Leon** | Observer. Watches the others from outside, never joins in, and distils general technology concepts into your knowledge base after every run. |

```mermaid
flowchart LR
  You -- idea --> Interview[Mona interviews] --> Spec --> Gate{You approve}
  Gate --> Arch[Bruno designs] --> Board[Board: tasks that can run together] --> Build[Bruno builds] --> Review[Fresh review] --> Accept[Vero tests]
  Accept -- fails --> Build
  Accept -- passes --> Merge --> More{Approved work left?}
  More -- yes --> Board
  More -- no --> Leon[(Leon distils concepts)] --> Propose[Mona proposes] --> Gate
```

### Install

```bash
npm i -g backlog.md
claude plugin marketplace add imtsingtoo/agents
claude plugin install app-studio@tsing-agents
```

This also installs the two design plugins listed under Credits. Set **Leon vault** in
`/plugin configure app-studio@tsing-agents` to the folder that contains Leon's `_brain`.

### Use

Open a folder for the app and run:

1. `/app-studio:discover <your idea>` to be interviewed and approve the features.
2. `/app-studio:build` to have it built. Run it again to resume.
3. `backlog browser` to watch the kanban board.

### What each app keeps

| File in `.studio/` | Contents |
| --- | --- |
| `brief.md` | problem, people, success, non-goals, questions for you |
| `research.md` | what already exists, and which outside facts were checked |
| `features.json` | features, criteria, your approval in your words, test evidence |
| `architecture.md` | how it is built and why |
| `decisions.md` | append-only log of what was decided and by whom |
| `lessons.md` | what Leon already knew, and what this app taught. These stay with the app |
| `mockups/` | screens as HTML, the journey, design tokens and components |
| `test-plan.md` | test cases for every criterion, written before the code |

The kanban board is in `.backlog/`, one Markdown file per task, managed by
[Backlog.md](https://github.com/MrLesk/Backlog.md). A task holds its assignee, plan,
notes, dependencies and the files it will touch. `studio.py parallel` uses the last
two to list the tasks that can run at the same time, and `studio.py preview` shows
the whole order before anything is approved.

`scripts/studio.py` manages `features.json`. It refuses to start a feature without
a recorded approval, to accept one without evidence for every criterion, or to
continue one whose scope changed after approval. It records approvals but cannot
prove who gave them, so the quotes are there for you to check.

### How Leon watches

A hook notes each agent's final report, tool calls and token counts when it finishes,
in the plugin's own data folder on your machine. At the end of a run Leon reads those notes and
files at most two new concept pages, each with a published source. App details stay in
the app's repository.

## Adding a team

Create `plugins/<team>/` with a `.claude-plugin/plugin.json`, then list it in
`.claude-plugin/marketplace.json`.

## Credits

- [frontend-design](https://github.com/anthropics/claude-plugins-official) by Anthropic, Apache 2.0, installed at a pinned commit.
- [diagram-design](https://github.com/cathrynlavery/diagram-design) by Cathryn Lavery, MIT, installed at a pinned commit.
- `skills/webapp-testing` is copied from [anthropics/skills](https://github.com/anthropics/skills), Apache 2.0.
