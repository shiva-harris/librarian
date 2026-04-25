# Prompting Guide for Claude Code

> Best practices for working with Claude Code, distilled from ~800 PRs on the Patina project.
> This is a living document — we refine it as new patterns emerge.

---

## Why This Exists

Most AI prompting advice is generic: "be specific," "give context," "iterate." That is true
but not useful. This guide captures the concrete, battle-tested patterns that actually move
the needle when collaborating with Claude Code on a real codebase over months of sustained
development.

These patterns were not designed upfront. They emerged from ~800 pull requests, dozens of
bugs caught (and caused), and hundreds of small corrections that got promoted into durable
rules. Every tip below exists because its absence caused a real problem at least once.

---

## 1. Front-Load Context in CLAUDE.md

**The pattern:** Put project rules, structure, naming conventions, and architecture in the
CLAUDE.md file that loads automatically — not in every individual prompt.

**Why it works:** CLAUDE.md is read at the start of every conversation. A 500-line CLAUDE.md
means your prompts can be five words ("fix the flyout animation") because the guardrails
are already loaded. Without it, you re-explain the same constraints in every session.

**In practice:** Patina's CLAUDE.md includes the full project tree, version-bump locations,
coding rules, design system behavior, brand system details, and PR workflow. A new
conversation starts with complete context before the first prompt is typed.

---

## 2. Name the Anti-Patterns Explicitly

**The pattern:** State what must *not* happen, with specifics.

**Why it works:** Positive rules ("write clean code") are aspirational but vague. Negative
constraints ("no green on the site — it is not part of any WSI brand palette") prevent the
specific mistakes that actually occur. They are concrete, testable, and leave no room for
interpretation.

**In practice:**
- "No green (`green-*`, `emerald-*`, `lime-*`, `teal-*`) in any site-facing UI"
- "No rounded corners in Patina or Today mode — exclusive to Trendy"
- "Never use apostrophes inside single-quoted JSX strings"
- "The word 'prototype' must never appear"

Each rule names the exact tokens, modes, or strings that are banned — not a vague category.

---

## 3. Turn Corrections Into Durable Rules

**The pattern:** When you correct something once, escalate the correction into CLAUDE.md
or a memory entry so it never needs repeating.

**Why it works:** One-time feedback in a chat message is forgotten after the session ends.
A rule in CLAUDE.md persists across every future conversation. The cost of promoting a
correction is low; the cost of re-explaining it across 50 sessions is high.

**In practice:** A branch reuse mistake became a CLAUDE.md section with a pre-commit
check command. A terminology correction ("skin" to "patina") became a standing rename rule.
A PR that accidentally amended a merged commit became a bolded workflow rule with a
detection command.

---

## 4. Provide Verification APIs

**The pattern:** Expose programmatic shortcuts that let Claude verify changes directly
instead of navigating through the UI manually.

**Why it works:** If verification requires 12 clicks through a UI, it gets skipped. If it
requires one line (`window.__PATINA.goTo('confirmation')`), it happens every time. The
cheaper you make verification, the more reliably it occurs.

**In practice:** Patina exposes a `window.__PATINA` dev console API with commands like
`goTo('checkout')`, `loadScenario('nla')`, `setBrand('west-elm')`, and
`setSetting('stylingMode', 'patina')`. CLAUDE.md documents these so Claude uses them
instead of clicking through the cart, adding items, and proceeding to checkout step by step.

---

## 5. Checklists Over Prose

**The pattern:** Use numbered or bulleted lists for any multi-step process or set of
requirements. Reserve prose for narrative context.

**Why it works:** Lists are unambiguous — each item is either done or not. Prose buries
requirements in paragraphs where individual items can be missed. A checklist is also
self-auditing: you can scan it and immediately see what was skipped.

**In practice:** Patina's CLAUDE.md has a PR documentation checklist (11 docs to update),
a version-bump table (4 locations that must match), and an image upload procedure (5 steps).
None of these are described in paragraph form.

---

## 6. Give the "Why" Alongside the "What"

**The pattern:** Every rule includes the reasoning behind it.

**Why it works:** Rules without reasoning are brittle — they get followed literally but
fail on edge cases the author did not anticipate. When Claude knows *why* green is banned
(not in any WSI brand palette), it can generalize to teal, lime, and emerald without
needing each one listed. The "why" turns a lookup table into a principle.

**In practice:**
- "No green — it is not part of any WSI brand palette, reads as off-brand"
- "Keep PRs to 1-3 files — so they are easy to review"
- "Never continue on a merged branch — squash-merges make old history diverge, causing conflicts"

---

## 7. Scope With Specificity

**The pattern:** Attach numbers, file paths, or concrete examples to every rule.

**Why it works:** "Write good commit messages" is unactionable. "1-2 sentences, focus on
the why not the what" is immediately usable. Specificity removes judgment calls and makes
compliance binary — either the rule is met or it is not.

**In practice:**
- "Keep PRs small (1-3 files)"
- "Version appears in 4 places: `src/App.jsx` line 1, `index.html` meta tag, `package.json`, `ControlPanel.jsx`"
- "Price scanline: cards use `flex flex-col` with `flex-grow` on the name, sale label reserves `min-h-[16px]`"

---

## 8. Session State in Memory

**The pattern:** At the end of a session, capture the current version, open work, key
decisions, and workflow reminders in a persistent memory file.

**Why it works:** Every new conversation starts cold. Without session state, Claude has to
re-derive the current version, recent changes, and active conventions by reading files —
which takes time and sometimes gets it wrong. A memory snapshot is a "save game" that lets
the next session pick up where the last one left off.

**In practice:** Patina's memory index tracks the current version, major features shipped,
open work items, banned terminology, and workflow reminders. A new conversation reads this
before doing anything else.

---

## Meta-Pattern: The Ratchet

All eight patterns share one property: they **ratchet forward**. A correction becomes a
rule. A rule gets a checklist. A checklist gets a verification API. Each improvement is
permanent — it does not decay between sessions or get forgotten when context rolls over.

The result is a collaboration that gets measurably better over time. Session 1 requires
heavy hand-holding. Session 100 requires a five-word prompt.

---

## Status

This document is actively maintained. As new patterns emerge from ongoing work, they will
be added here. If you discover a pattern that consistently improves collaboration quality,
propose it as a candidate for this guide.

*Last updated: v1.0.8.25*
