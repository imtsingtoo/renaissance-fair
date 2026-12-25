---
name: ux-standards
description: Design standards for app interfaces, covering hierarchy, states, accessibility and copy. Use when specifying, designing or reviewing a user interface.
---

# UX standards

Follow the owner's designs when they exist. These rules win over a design skill's
own style where the two differ.

## Before designing a screen

Name the one thing the person came to do. It gets the strongest visual weight
and the shortest path. Everything else is secondary or on another screen.

Use the platform's conventions (Apple's Human Interface Guidelines, Material
Design, common web patterns) unless breaking one solves a real problem. When you have a good
reason for an unusual design, or one borrowed from another field, mock it up beside the usual
one and walk the same task through both. Keep the one that takes less effort or fewer
mistakes, and record it as a `TRIED` decision, with what it was compared with.

## Phones first

Design every screen for a phone, then use the extra room on wider ones. Do this unless
the brief says that nobody will open the app on a phone.

- Put what the person came to do on the first screen, before any scrolling. On a small
  phone that is 360 by 640 pixels. Each thing added pushes something else out of sight.
- The phone version can do everything the wide one can. Reorder or fold things away
  before removing them.
- Put the main action in the middle or lower part of the screen, and nothing important under
  a notch, the system bars or the keyboard. People change their grip all the time, and
  [tap the middle most accurately](https://uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php).
- Nothing depends on hovering. What a tooltip says also has to be reachable by touch.
- Nothing makes the page scroll sideways, down to 320 pixels wide. Fix what is too wide
  and never hide the overflow. A wide table scrolls inside its own box or becomes a list.
- Many people enlarge their text. At 200% nothing is cut off or covered: long words and
  addresses wrap, and fields keep to the width of the screen.
- After every press, the answer is on the screen without scrolling, also when something
  went wrong. When the app sends someone to a field, its label is in view too.
- In a list, the whole row can be tapped, not only the name in it. Keep one short link on the
  name and stretch its area over the row. A link around everything makes a screen reader
  [read it all out](https://adrianroselli.com/2020/02/block-links-cards-clickable-regions-etc.html).
- Links shared in a social or chat app often open in that app's own browser. Open no new
  windows, and offer copying in case sharing or downloading is refused there.
- Ask for as little typing as possible. Give each field the matching keyboard and
  autofill, and text of at least 16 pixels, or iPhones zoom in on it. Never turn off
  pinch zoom.
- People get interrupted and lose signal. Keep what they typed, and keep pages light.

## Every screen has more than one state

Specify each that applies. Specs that describe only the ideal state are where
unfinished-looking apps come from.

| State | It must |
| --- | --- |
| First use or empty | say why it is empty and offer the first action |
| Loading | show that work is happening, without shifting the layout |
| Partial | still look intentional with one item |
| Overfull | survive long names, many rows and missing images |
| Error | say what happened and how to recover, and keep the person's input |
| Success | confirm the result and point to what is next |

## Visual rules

- Set type, colour and spacing as shared tokens. Reuse components before making
  a variant.
- Show hierarchy with size, weight and spacing before colour.
- Group related controls. Keep destructive ones apart, and offer undo in
  preference to a confirmation.
- Split long flows into steps and show progress.
- Give the app a point of view that suits its purpose. Stock gradients, a grid of
  identical cards and decorative icons are signs that nobody chose.

## Accessibility: WCAG 2.2 AA

- Text contrast of at least 4.5:1, or 3:1 for large text and for controls.
- Pointer targets of at least 24 by 24 CSS pixels. Aim for 44 on touch.
- Everything works from the keyboard, with a visible focus that sticky headers
  do not cover.
- Dragging always has a non-dragging alternative.
- Labels on every field, text alternatives on meaningful images, and meaning
  never carried by colour alone.
- Sign-in does not depend on memory or puzzles: allow paste and password managers.

## Copy

Buttons name the action: "Send reminder", not "Submit". Errors avoid blame and
codes. Use one word for one thing throughout the app. Read each label beside its
neighbours, because they can change what it seems to mean.

## Checking a build

Look at it, with its real text, at 320, 375, 768 and 1280 pixels wide, with the keyboard
only, and in dark mode if it is supported. Look again at 390 with the text at 200%, and
with a phone held sideways. Do the main journey at 375 with touch. Run an
automated accessibility check, then remember it catches only some of the problems.

A mockup or diagram loads nothing from other sites, fonts included. Use system fonts or
files kept beside it.

## Sources

[Figma UI design principles](https://www.figma.com/resource-library/ui-design-principles/) ·
[Designing for different UI states](https://uxdesign.cc/designing-for-different-ui-states-87d60130f85f) ·
[What's new in WCAG 2.2](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/) ·
[WCAG: resizing text to 200%](https://www.w3.org/WAI/WCAG21/Understanding/resize-text.html) ·
[NN/g on mobile UX](https://www.nngroup.com/articles/mobile-ux/) ·
[Chrome: adapting to form factors](https://developer.chrome.com/docs/modern-web-guidance/guides/user-experience/form-factor-adaptation.md.txt) ·
[Mobile form inputs](https://specification.website/spec/accessibility/mobile-form-inputs/)
