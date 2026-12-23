# Renaissance Fair

A team of agents that takes an app idea from interview to working software.

| Agent | Role |
| --- | --- |
| **Mona** | UX/PM. Interviews you, writes acceptance criteria, mocks up screens from your wireframes or from scratch, looks for gaps in the features, researches what is next. |
| **Bruno** | Developer. Designs the architecture and builds approved features on branches, with tests and pull requests. Several copies can work side by side. |
| **Vero** | QA. Plans tests before a feature is built, then tests the running app against every criterion. Never changes the code. |
| **Luca** | Observer. Watches the others from outside, never joins in, and reports where the tokens went and why. |
| **[Leon](https://github.com/imtsingtoo/agent-leon)** | Memory. Recalls what you already know before a run, and distils general technology concepts into your knowledge base after it. |

```mermaid
flowchart TD
  You([Your idea and any wireframes]) --> Interview[Mona interviews you] --> Spec[Mona writes the features]
  Spec --> Screens[Mona mocks up the screens] & Plan[Vero plans the tests]
  Screens & Plan --> Gaps{Mona checks for gaps}
  Gaps -- found some --> Spec
  Gaps -- none left --> Gate{You approve}
  Gate --> Arch[Bruno designs] --> Board[Board: tasks that can run together] --> Build[Bruno builds] --> Review[Fresh review] --> Accept{Vero tests}
  Accept -- fails --> Build
  Accept -- passes --> More{Approved work left?}
  More -- yes --> Board
  More -- no --> Luca[Luca reports tokens] --> Leon[(Leon distils concepts)] --> Propose[Mona proposes what is next] --> Gate
```

## Install

```bash
npm i -g backlog.md
claude plugin marketplace add imtsingtoo/renaissance-fair
claude plugin install renaissance-fair@tsing-agents
```

This also installs the two design plugins listed under Credits. Set **Leon vault** in
`/plugin configure renaissance-fair@tsing-agents` to the folder that contains Leon's `_brain`.
The knowledge base has [its own repository](https://github.com/imtsingtoo/agent-leon), with instructions for setting up a vault.

## Use

Open a folder for the app and run:

1. `/renaissance-fair:discover <your idea>` to be interviewed and approve the features.
2. `/renaissance-fair:build` to have it built. Run it again to resume.
3. `backlog browser` to watch the kanban board.

**Wireframes:** give Mona photos of sketches, screenshots, PDFs or a Figma link during
`discover`, or put the files in the app's `.studio/wireframes/` first. The mockups follow
your screens and layout, and Mona tells you about anything that had to change.

## What each app keeps

| File in `.studio/` | Contents |
| --- | --- |
| `brief.md` | problem, people, success, non-goals, questions for you |
| `research.md` | what already exists, and which outside facts were checked |
| `features.json` | features, criteria, your approval in your words, test evidence |
| `architecture.md` | how it is built and why |
| `decisions.md` | append-only log of what was decided and by whom |
| `lessons.md` | what Leon already knew, and what this app taught. These stay with the app |
| `usage.md` | where the tokens went, from Luca |
| `wireframes/` | your own drawings, kept unchanged |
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

## Where the tokens go

When an agent finishes, a hook writes down what it spent and on what, in the plugin's data
folder on your machine. This is done by a script, so tracking costs no tokens. At the end
of a run Luca explains the numbers in `.studio/usage.md`: by agent, job, feature, kind of
token and tool. Ask "where did the tokens go?" at any time, inside the app's folder.

It counts only work done in a folder that has `.studio/`. Shares of cost use relative
prices, so they compare agents but do not add up to a bill.

## Adding a team

Create `plugins/<team>/` with a `.claude-plugin/plugin.json`, then list it in
`.claude-plugin/marketplace.json`.

## Credits

- [frontend-design](https://github.com/anthropics/claude-plugins-official) by Anthropic, Apache 2.0, installed at a pinned commit.
- [diagram-design](https://github.com/cathrynlavery/diagram-design) by Cathryn Lavery, MIT, installed at a pinned commit.
- `skills/webapp-testing` is copied from [anthropics/skills](https://github.com/anthropics/skills), Apache 2.0.

## License

[MIT](LICENSE), except `skills/webapp-testing`, which keeps its own Apache 2.0 license.
