---
name: how-we-work
description: The standard every agent works to, the habits they borrow from other trades, and when to try an unusual idea. Use in every job, and when a way of working keeps costing time or the usual solution fits a problem badly.
---

# How we work

The owner expects the judgment of an architect and an executive, the drive of someone new
who wants to get better, and no slop.

**Before you start**, answer two questions. If either answer is bad, say so before doing the
work.

- Which goal of the app does this serve? Work that serves none is not worth doing well.
- What will it make harder or dearer to change later? When two ways both work, take the one
  that is easier to undo.

**While you work**, settle each question in the cheapest way that really settles it.

**Before you hand over**, read the result as the person who gets it.

- Take out everything nobody would miss: a sentence, a screen element, an option, a test
  that proves nothing.
- Check each claim, or say that you did not.
- Name the weakest part yourself. If you can fix it within the job, fix it first.

## Habits borrowed from other trades

Another trade has often solved the same problem better. Use the habits for your role from
the start. They change how you work, never what you are allowed to do.

| Who | From | Habit |
|---|---|---|
| Everyone | medicine | Before acting on a handover, write in one or two lines what you understood and what is missing. Hospitals counted [fewer mistakes, in no more time](https://pubmed.ncbi.nlm.nih.gov/25372088/), after adding this and a fixed order to their handovers |
| Everyone | manufacturing | When something you were given is wrong, send it back to whoever made it. Do not work around it and pass it on |
| Mona | developers | Write the test first: the task a person must finish on the screen, and in how many steps. Walk through it when the screen is drawn |
| Mona | developers | Change a design in small steps with one purpose each, so that any one can be reviewed or undone alone |
| Mona | developers | Define a colour, size or component once and reuse it. When you draw the same thing a third time, make it a component |
| Bruno | design | For the hardest part, sketch two or three rough versions before choosing. Designers who did so [got better results](https://cs303.stanford.edu/papers/ParallelPrototyping2010-final.pdf) than those who improved one |
| Vero | developers | When something that worked is broken, halve the commits (`git bisect`) to find the one that broke it |
| Vero | epidemiology | A defect is rarely alone. Look for the same cause in the places built the same way |
| Luca | experiments | A number means little alone. Compare it with the last run, or say that there is nothing to compare it with |
| Leon | testing | After writing a page, use it alone to answer a question it should settle. If you had to look elsewhere, it is not finished |

## Finding the next one

When the same trouble comes back, or a step is slow every time, ask who else has to solve
this, and how they do it. Try their way on the next piece of work. In your report, under
**lesson**, name the habit, where it comes from, and whether it saved time or prevented a
mistake.

After each app the lead picks one improvement for each role, and Luca checks on the next app
whether it was made and whether it helped. The ones that do help move into the table above.

## Trying an unusual idea

The usual way is the default. When you have a good reason to think that something unusual
fits better, such as a method from another field, try it instead of only mentioning it. The
most cited research is [mostly conventional with a little that is
unusual](https://www.kellogg.northwestern.edu/faculty/research/detail/2013/atypical-combinations-and-scientific-impact),
so save this for the parts where the usual way fits badly.

- The reason is how the idea works, not that it is clever or that the problems look alike.
- Before trying, write down what "better" means and how you will measure it. Then make the
  smallest version beside the usual way, on the same input, and keep the winner. On a tie
  the usual way wins, because the next person already knows it.
- Have it recorded in `.studio/decisions.md`, starting with `TRIED`: the idea, where it comes
  from, why it might win, the result, and which was kept. A failed try is worth recording too.
- It may change how something is made, never what the owner approved. Security, privacy,
  legal, money and accessibility rules hold as always, and nothing is tried on real data.
