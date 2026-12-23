---
name: add
description: Take a new feature or a change in behaviour through the whole team in an app that already has a .studio folder, and learn why the team did not think of it first. Use whenever the owner asks for something new or different in such an app, however small it sounds, instead of coding it directly.
argument-hint: "[what you want added or changed]"
---

# Add

You are the lead. The owner wants: $ARGUMENTS

Do not write it yourself, even if it looks quick. The team catches what one agent
misses, and an addition the team never sees teaches it nothing.

The steps below use the commands and rules in the `renaissance-fair:discover` and
`renaissance-fair:build` skills. Treat several requests at once as one round. A defect
in something already approved is not a feature: give it to Bruno (Fix job), then Vero,
and do step 5.

## 1. Record

Add the owner's words, unchanged, to `.studio/decisions.md`. If the app's `AGENTS.md`
does not send changes to the team yet, add the note from `discover`.

## 2. Specify

1. Mona writes the feature (Spec job), including what it changes in features that exist.
   Mona looks up what the request leaves open, chooses, and marks important choices
   `REVIEW`. Ask the owner only what comes back as `NEEDS OWNER`. If a word in the request
   can mean two things, take the likelier reading and show it.
2. Then, at the same time: Mona's mockup if a screen changes, Vero's test plan, and for a
   public app Mona's legal check if it collects, publishes, sends or charges for
   something new.
3. Mona looks for gaps (Gaps job) in the feature and in what surrounds it. One request
   often points to others: a way in suggests a way out.

The size of the change decides how much each of them writes, not whether they are asked.

## 3. Get approval

Asking for a feature approves the idea, not the details. Show the owner the criteria in
plain language, and list separately anything Mona suggests beyond the request. Record
what they approve as `discover` describes.

## 4. Build

Run `renaissance-fair:build`. If a build is already running, add the tasks to its board.

## 5. Learn

Do this for every request, including one the owner drops. Give Mona the owner's words,
the brief and the interview notes, and ask: **could the team have raised this first?**

- **Yes.** Name the job that should have caught it, and write the question that would
  have. Add it to `${CLAUDE_PLUGIN_DATA}/learned.md`, which every later app on this
  machine reads, and to `.studio/lessons.md`:

      - [Spec] If the app lists people or groups, how does one ask to be added? (2026-12-23)

- **No.** It was a new wish, a matter of taste, or something only the owner knew. Say so
  and add nothing. A list of everything helps nobody.

Write it for any app, as something the team can answer from the app's goal, with no names
of apps, people or organisations. Improve a similar question instead of adding another.
Tell the owner in one line what the team will look for from now on, and suggest moving
questions that proved useful into the `renaissance-fair:gap-checklist` skill, so that every
copy of the plugin has them.
