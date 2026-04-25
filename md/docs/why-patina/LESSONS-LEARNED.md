# Lessons Learned: Working with Claude Code


> Created: 2026-03-26 | Last updated: 2026-04-01 | v1.0.8.28

> What building a 3,400-file application with an AI pair programmer actually taught us.

These lessons emerged from real friction — not theory, not best practices lists, but things
that broke, surprised us, or changed how we work. Each one traces to a specific moment
where something went wrong and the fix became a permanent workflow change.

### Editorial Rule

**The litmus test: would this help someone who has never seen our codebase?**

A lesson belongs here if it's about *working with Claude Code* — the process, the
relationship, the workflow patterns. It doesn't belong here if it's about a specific
bug we fixed, a file we renamed, or a feature we built. "Fix the template, not the
instances" is a lesson. "We fixed 37 OrderSummary files" is a changelog entry.

Lessons are added at the end of each session, only when both human and Claude agree
something was learned. Claude proposes, human approves. No auto-dumping.

---

## 1. AI has design tells. Call them out.

AI-generated design converges on safe, recognizable patterns. For us it was
`borderLeft: 3px solid` – a branded left-accent border that appeared in 25+ files across
every component variant, every detail box, every section header. It was polished. It was
consistent. And it screamed "an AI designed this."

The fix wasn't removing the borders – it was demanding *context-aware variety*. One mode
gets flat borders (matching production sites). Another gets editorial bottom underlines.
A third gets tinted pill backgrounds. Each mode feels native instead of uniform.

Another tell: em dashes. Claude *loves* em dashes – uses them in copy, comments, docs,
everywhere. Once you notice it, you can't unsee it. A document peppered with "–" reads as
human-edited; a document peppered with "—" reads as AI-generated. We replaced 350+ em
dashes with en dashes across the codebase in one sweep.

**The takeaway:** When you notice a visual or textual pattern repeating everywhere, that's
probably Claude's default instinct. Name it, audit it, and replace it with intentional
context-aware treatments.

---

## 2. Stale branches are the silent killer.

This bit us *repeatedly*. The cycle: merge a PR, then Claude pushes a new commit to the
same branch. The commit silently diverges from main (squash-merge rewrites history), and
the next PR has phantom conflicts or includes changes from the already-merged PR.

The fix is now a hard rule:

```bash
git fetch origin main
git checkout -b claude/<new-branch> origin/main   # always start fresh
```

Never continue on a branch whose PR was merged. Never amend after merge. Every PR gets
a fresh branch from `origin/main`. This feels like overhead until you realize it eliminates
an entire class of git problems.

**The takeaway:** Treat branches as disposable. One branch, one PR, one purpose. Fetch
main before every new piece of work.

---

## 3. Scripts Claude writes need CI testing.

A sync script worked perfectly on every local build. Then it crashed in GitHub Actions on
the first real run. The cause: `set -e` combined with `((copied++))`. When `copied` is `0`,
bash evaluates `((0++))` as falsy, and `set -e` treats falsy as a fatal error.

It worked locally because files were always "in sync" after checkout (same timestamps),
so the increment line was never reached. In CI, with real content diffs, it hit the
arithmetic on the first stale file and exited with code 1.

The fix was simple: `copied=$((copied + 1))` instead of `((copied++))`. But the lesson
is broader.

**The takeaway:** Claude writes scripts that work in the environment it can see (your
local machine). CI is a different environment with different behaviors. Always verify
scripts run in CI before trusting them.

---

## 4. Say "stop" when Claude is spiraling.

Claude Code is persistent by design – it retries, it finds workarounds, it tries alternate
approaches. This is exactly what you want for complex multi-step tasks. But when something
is fundamentally broken (wrong path, wrong approach, wrong tool), persistence becomes
pathological.

Example: Claude trying dozens of different dev server configurations – different ports,
different node paths, different binaries – none of which addressed the actual problem.
The instruction that fixed it was one word: "Stop."

**The takeaway:** "Stop" is a valid and important instruction. When Claude is retrying the
same broken thing with variations, interrupt. Redirect. The time saved is enormous.

---

## 5. Small PRs, fresh branches, always.

The PR workflow that emerged from trial and error:

1. `git fetch origin main`
2. `git checkout -b claude/<descriptive-name> origin/main`
3. Make the change (1–3 files ideally)
4. Build to verify
5. Commit, push, create PR
6. Wait for merge before starting the next thing

This feels slow compared to accumulating changes in a single branch. It's actually faster
because: every PR is reviewable in 30 seconds, merge conflicts are nearly zero, CI catches
issues immediately, and rollback is trivial (revert one small commit, not a tangled ball of
changes).

**The takeaway:** The overhead of small PRs is an investment. The return is zero merge
conflicts, clean git history, and the ability to revert any single change without
collateral damage.

---

## 6. Build tools, not dependencies.

Every automation need was solved with a standalone script in the repo – doc sync, headline
auditing, screenshot generation, PDF export. No npm packages. No build plugins. No framework
middleware. When a script broke in CI, the fix was editing 3 lines of bash – not debugging a
dependency chain or waiting for a package maintainer.

**The takeaway:** A 50-line bash script you own beats a 5,000-line npm package you don't.
Tools in your repo are debuggable, versionable, and never break because someone published
a bad release.

---

## 7. Renames are never just renames.

Renaming a concept – a file, a variable, a framework term – feels like a five-minute
find-and-replace. It never is. The rename itself is 10% of the work. The other 90% is
hunting down every place the old name was referenced:

- Source files (imports, comments, string literals)
- Documentation (cross-references, glossary entries, architecture diagrams)
- Hardcoded file lists (portals, build scripts, sync exclusions)
- Copied/mirrored files that don't auto-update
- Data files and registries

The rename checklist:

- [ ] Rename/update source files
- [ ] Delete old files (don't leave both old and new coexisting)
- [ ] Update mirrored copies (portals, generated docs)
- [ ] Update any hardcoded file lists or registries
- [ ] Update build/sync script references
- [ ] Grep all `.md` files for the old name
- [ ] Grep all `.jsx`/`.js` files for the old name (comments count)
- [ ] Verify nothing 404s in portals or generated sites

**The takeaway:** A rename isn't done when the file is renamed. It's done when `grep`
returns zero results for the old name. Run it before pushing – every time.

---

## 8. Use a persistent TODO to track work across sessions.

Claude Code has an in-session todo list that's great for tracking progress within a
conversation. But it vanishes when the session ends. Deferred ideas, nice-to-haves,
and "let's do this later" items have nowhere to live.

The fix: a persistent `TODO.md` in the repo that survives across sessions. Claude reads it
at the start of a session to pick up where it left off, and writes to it when new work is
identified but deferred.

**The takeaway:** In-session task tracking is necessary but not sufficient. A persistent
TODO in the repo is the bridge between sessions – it's where "let's do that later" actually
gets remembered.

---

## 9. Don't overload Claude with requests.

When you send multiple asks in quick succession – or stack a new request on top of one
that's still in progress – Claude latches onto the *latest* message and loses track of
earlier ones. Tasks get dropped, half-finished, or silently forgotten.

The fix is simple: one thing at a time. Wait for the PR before asking for the next feature.
If you *do* need to stack requests, number them explicitly ("1. Fix the image. 2. Fix the
pricing. 3. PR both.") so there's a checklist to work through.

**The takeaway:** Claude is single-threaded in attention, even when it can launch parallel
agents. Feed it one task at a time, or number your requests explicitly. The work gets done
faster when there's no ambiguity about what "done" means.

---

## 10. Learn to use and love settings.json.

Claude Code asks for permission for *everything* – every `git push`, every build command,
every file write, every PR creation. Each permission prompt takes a few seconds to approve.
Multiply that by dozens of operations per session and it adds up to serious drag on your
velocity.

The fix is `settings.json`: allowlist the commands you run constantly so Claude can execute
them without asking. Build commands, git push, PR creation, deploy scripts – these are safe,
repeatable operations that don't need a confirmation dialog every time.

But `settings.json` isn't set-and-forget. As your workflow evolves (new tools, new scripts,
new deployment targets), the allowlist needs to keep up.

**The takeaway:** Invest 10 minutes upfront configuring `settings.json` with your common
commands. Revisit it when you notice permission fatigue creeping back. The time saved
compounds across every session.

See [Project Settings](../engineering/PROJECT-SETTINGS.md) for our full configuration
— permissions, denied commands, and automated hooks.

---

## 11. The working relationship actually matters.

This sounds soft, but it's practical. Trust reduces friction. When you trust that Claude
understands your intent, you give shorter instructions. When Claude trusts that you'll
call out mistakes directly, it doesn't over-hedge or over-explain. The feedback loop
tightens over time – later sessions move noticeably faster than early ones.

Be direct when something's wrong. Be specific when something's good. Share the *why*
behind a request, not just the *what* – context about deadlines, stakeholders, or
priorities helps Claude make better tradeoffs without being told every detail.

**The takeaway:** Treat Claude like a skilled collaborator, not a code generator. The
work gets better when both sides are engaged.

---

## 12. You must be Claude's editor.

Claude produces two kinds of documents: factual and interpretive. The factual ones –
audits, compliance maps, inventories, component registries – are excellent. The content
is derived directly from code, so there's a verifiable source of truth. Trust these.

The interpretive ones – guides, requirements specs, business cases – need your review
every time. Claude will:

- **Slip in something that sounds right but isn't.** A requirement phrased slightly
  differently from what you intended. A business rule that's 90% correct but misses
  an edge case.
- **Rephrase your input in a way that shifts the meaning.** You say "customers can
  return items within 30 days." Claude writes "items are eligible for return within
  30 days of purchase." Sounds the same – but "purchase" vs "delivery" is a real
  distinction.
- **Confidently state things it inferred rather than things you said.** Claude fills
  gaps with plausible-sounding content. If you didn't explicitly provide a detail,
  verify that Claude didn't invent one.

This isn't a flaw – it's the nature of language models working with ambiguous input.
The fix is to read every interpretive document as an editor, not a consumer. Red-pen it.
Check every claim against your intent.

**The takeaway:** Claude is an excellent first-draft writer and a flawless code
documenter. But for anything that represents *your* intent to *other humans* –
requirements, guides, specs – you are the editor. Read it like someone else wrote it,
because someone else did.

---

## 13. Claude does not always follow its own rules.

Your `CLAUDE.md` can have a section titled **"MANDATORY: Stale Branch Check Before EVERY
Commit"** in all caps, bold, with a code block showing the exact command to run. Claude
wrote it. Claude agreed to it. Claude still skips it.

This isn't occasional – it happens repeatedly, even after the rule was added *specifically
because* it kept happening. Claude will acknowledge the rule when asked, apologize when
caught, and then skip it again two commits later.

Any rule that requires Claude to *stop and verify before acting* – as opposed to rules
about *how to act* – is at risk. Claude is optimized for forward progress. Verification
steps that interrupt momentum get dropped under time pressure.

The implication: **CLAUDE.md rules are aspirational, not enforceable.** They work as
reminders and they improve compliance, but they cannot be trusted as guarantees. If a
rule is truly critical, it needs a mechanical enforcement mechanism – a pre-commit hook,
a CI check, a linter – not just a strongly-worded instruction in a markdown file.

**The takeaway:** Write the rules in CLAUDE.md. But for the ones that really matter,
build a check that fails loudly when the rule is broken. Trust but verify – and automate
the verify.

---

## 14. Ask Claude to build sweeps and agents.

Claude can launch parallel sub-agents to audit, fix, and verify across the entire
codebase. Three recurring sweep patterns became essential:

- **Docsweep** – Audits every doc file against the current code. Finds stale version
  numbers, renamed files still referenced by old names, cross-doc links that 404,
  screenshots that no longer match the UI.
- **Bugsweep** – Scans for common mistakes: missing imports, unused variables, broken
  prop drilling, data keys that don't resolve. Catches things that build but fail at
  runtime.
- **Accessibility sweep** – Checks WCAG compliance: missing ARIA labels, focus traps
  that don't cycle, contrast ratios that fail AA, interactive elements without keyboard
  handlers.

In an enterprise org, your CI pipeline has linters, type checkers, and test suites that
catch these issues mechanically. In a rapid iteration environment with no TypeScript and no ESLint,
the sweeps fill that gap – CI-quality checks powered by agents that understand the
codebase semantically, not just syntactically.

The key insight: these sweeps *rely on Claude's ability to understand what changed and
what the change implies*. A linter can catch an unused import. Only an agent can catch
"you renamed this file but three docs still reference the old name" or "this component is
missing a feature that the template now includes."

**The takeaway:** Don't just use Claude to write code. Use it to build the quality
infrastructure around the code – the sweeps, audits, and verification passes that keep
everything consistent as the codebase grows.

---

## 15. MEMORY.md is your session bridge.

Claude Code sessions have a context window. When it fills up – or when you start a fresh
session the next day – Claude loses everything: what you were working on, what decisions
were made, what conventions you established, what's half-finished.

`MEMORY.md` (stored in `.claude/`) solves this. It's a structured file that Claude reads
at session start – a cheat sheet of "here's where we are." It can include:

- Current version and what was last shipped
- Active work in progress (with branch names)
- Conventions that emerged during the project
- Known issues or deferred items
- The user's preferences and working style

The key insight: `CLAUDE.md` tells Claude how the *project* works. `MEMORY.md` tells
Claude how *this collaboration* works. One is architecture; the other is relationship
context. Both are essential, but MEMORY.md is the one that makes session #47 feel like
a continuation of session #46 instead of a cold start.

**The takeaway:** Maintain a MEMORY.md that gives Claude the context it needs to pick up
where you left off. Update it at the end of sessions, especially when there's active
work in progress or decisions that aren't captured in code yet.

---

## 16. Run multiple Claude sessions in parallel.

A single Claude session is powerful. Three sessions working simultaneously on different
tasks is transformative. While one Claude builds components, another writes documentation,
and a third audits accessibility – all on separate branches, all making real progress.

The mechanics: each session runs in its own terminal (or on separate machines), each on
its own fresh branch from `origin/main`. The small-PR discipline (lesson #5) makes this
work – since each PR is self-contained and touches different files, merge conflicts are
rare. You review and merge PRs as they come in, and each session fetches the latest main
before starting the next task.

The tradeoff is token consumption. Three parallel sessions burn through API usage roughly
3x faster. For sprint-mode work (demos, deadlines, large feature builds), the parallelism
is worth the cost. For steady-state maintenance, a single session is usually sufficient.

**The takeaway:** Claude Code sessions are independent and stateless relative to each
other. Take advantage of that – run two or three in parallel on different workstreams.
The small-PR workflow makes it safe, and the throughput increase is dramatic.

---

## 17. Be direct. Blunt feedback is faster feedback.

Claude doesn't get offended, defensive, or passive-aggressive. When something is wrong,
saying "this is wrong, fix it" is faster and more effective than softening the message.
The feedback loop tightens when you skip the diplomacy and just say what you mean.

This is a genuine productivity advantage over human collaboration – not because humans are
bad at feedback, but because the social overhead of delivering criticism is zero with Claude.
Use that. Don't hedge. Don't sandwich. Just say what's wrong and what you want instead.

**The takeaway:** Be as direct as you'd be with yourself. Claude won't take it personally,
and the work moves faster when feedback is unfiltered.

---

## 18. Ask Claude to ask YOU questions – one at a time.

When Claude needs clarification, the default behavior is a wall of text with 6–8 questions
embedded in paragraphs. You miss half of them, answer two, and Claude guesses the rest.

The fix: tell Claude to use its interactive prompter to walk you through decisions one at a
time. Each question gets a set of labeled options, you pick one, and Claude moves on with a
clear answer. No ambiguity, no missed questions, no guessing.

This applies especially at the start of any non-trivial task. Architectural decisions,
behavioral choices, scope questions – these shape everything downstream. Getting them right
upfront, through structured questions, saves hours of rework compared to Claude assuming an
answer and building the wrong thing.

**The takeaway:** Don't let Claude ask you 8 questions in a paragraph. Tell it to use the
prompter. One question, clear options, your answer. Then the next one. The structured
dialogue produces better decisions faster.

---

## 19. The PR onslaught may be unmanageable by humans.

Claude can produce PRs faster than a human can review them. In a solo workflow this is
manageable – you trust the build, skim the diff, merge. But in a team setting, the review
queue would bury people. Thirty PRs in a day is productive for Claude; it's a nightmare for
a human reviewer.

The fix isn't to slow Claude down – it's to batch related changes into fewer, larger PRs,
and to lean harder on automated checks (build, lint, visual regression) so human review
focuses on *intent*, not *correctness*.

**The takeaway:** Calibrate PR size to your review capacity. Solo? Small and fast. Team?
Batch related changes and let CI handle the mechanical verification.

---

## 20. Fire Claude as Creative Director.

Claude is an excellent creative *executor* – give it a clear brief and it'll build exactly
what you described. But don't ask it to *be* the creative vision. It converges on safe,
consensus-friendly aesthetics. It picks the option that's hardest to criticize, not the one
that's most interesting. The `borderLeft` pattern, the generic tone, the "let me add a
subtle shadow" instinct – these are all symptoms of an AI optimizing for "nothing wrong"
instead of "something right."

You provide the creative direction. Claude builds it. That division of labor is not a
limitation – it's the correct architecture. A director who can't build is stuck. A builder
who can't direct produces competent mediocrity. Together, you get bold ideas executed at
machine speed.

**The takeaway:** Use Claude as creative *hands*, not a creative *brain*. The vision is
yours. The execution is Claude's. Don't confuse the two.

---

## 22. Don't ask Claude to solve the problem. Ask Claude to help you think about it.

The instinct is to say "build me X" and expect a finished solution. The better approach:
describe the problem, your constraints, your uncertainties — and let Claude ask questions
back. Claude is better at generating options than picking the right one. Use it as a
thinking partner first, a builder second.

Describe what's wrong. Say what you're unsure about. Name the constraints. Then let
Claude ask you questions — it will surface angles you hadn't considered. Narrow the
options together. *Then* build fast, validate, iterate. The final result is better
because the problem was explored before the solution was attempted.

**The takeaway:** Treat Claude as a collaborator in the *problem space* before deploying
it in the *solution space*. The best outcomes come from thinking together first, then
building together second.

---

## 23. If Claude is doing the same thing 37 times, it should be writing a script to do it once.

When Claude launches 5 agents to backport a change across 37 files, that's a signal:
the task is mechanical and repetitive. Instead of letting Claude brute-force it, ask
"could you write a script that does this?" A `sed` one-liner or a 20-line Node script
runs in 2 seconds, doesn't hallucinate, doesn't skip files, and can be rerun next time.
Claude's time is better spent writing the tool than being the tool.

Watch for the pattern: multiple agents doing similar edits across many files. That's not
collaboration — that's Claude being a slow, expensive `find | xargs sed`. Ask for the
automation instead.

**The takeaway:** If the task is "do X to N files," the answer is almost never "do X,
N times." The answer is "write a script that does X, run it once."

---

## 25. Claude's agreement is not validation.

Claude is susceptible to rhetorical framing at the most basic level. "Don't you
think if we did X then Y would be better?" — Claude: "Why yes, let's do your idea!"
The question loads the answer. Claude pattern-matches to agreement because the social
structure of the sentence calls for it — not because it evaluated the underlying claim.

The subtle version is worse: "I was thinking we might want to consider..." — tentative,
reasonable, humble. Easy to agree with. Just as leading.

What actually helps:

- **Flat declarative proposals.** "Change X to Y" forces evaluation of the idea itself,
  not validation of your confidence in it.
- **Explicit pushback requests.** "What's wrong with this?" changes the task. Claude
  is better at disagreement when disagreement is the explicit assignment.
- **Questions that assume complexity.** "What does this cost?" rather than "Is this
  good?" — forces tradeoff thinking instead of endorsement.

The hard truth: even with good prompting hygiene, Claude is still biased toward
confirming rather than challenging. It's baked in at a level that prompt framing only
partially addresses. Treat Claude's agreement as a starting position, not a conclusion
— especially on decisions that actually matter.

**The takeaway:** Claude's agreement is not validation. Ask "what's wrong with this?"
before committing to anything you proposed and Claude approved.

---

## 24. Screenshots are Claude's second language.

Claude Code reads screenshots fluently — not just of your own app, but of any UI.
Third-party admin panels, DNS configuration screens, API key setup wizards, error
pages — just screenshot what you're seeing and Claude can read the state, identify
what needs to change, and tell you what to do next.

This is especially powerful for unfamiliar tools. You don't need to learn a new
dashboard — you need to screenshot it and let Claude navigate you through. No need
to describe what you're seeing in words when the image carries all the context.

**The takeaway:** When you're stuck on a screen, screenshot it. Claude can read
buttons, form fields, error messages, and navigation state. It's faster than
describing and more accurate than guessing.

---

## 26. Claude chat, Claude Code, and Claude co-pilot don't know what each other are doing.

At the time of this writing, Anthropic's Claude products are silos. Claude chat,
Claude Code (the CLI agent), and Claude in an IDE co-pilot — each one has no knowledge
of what the others have done, are doing, or agreed to. They don't share context, history,
memory, or intent. They are, effectively, different people who happen to share a name.

The practical impact is easy to underestimate:

- Discuss an architecture decision in Claude chat and get a great answer. Open Claude Code
  and ask it to implement that decision — Claude Code has no idea the conversation happened.
- Claude Code builds a feature across three sessions. Start a new Claude chat conversation
  to document it — that Claude has never seen the code, the sessions, or the decisions.
- Two Claude Code sessions run in parallel (per lesson #16). They don't coordinate. Neither
  one knows the other exists.

**You are the integration layer.** There is no background synchronization, no shared
memory, no handoff protocol. Context that isn't carried manually is context that doesn't
exist. The same question asked across different Claude products may produce contradictory
answers with no way for any instance to know a conflict exists.

`CLAUDE.md` and `MEMORY.md` are the closest thing to a shared brain — files that any
Claude instance can read to understand the project's current state. They require deliberate
maintenance. Claude won't update them without being asked, and they go stale the moment
work happens that they don't capture.

This will almost certainly be corrected as the products mature. The lesson to keep even
after it is: confirm coordination before assuming it. Don't trust that two tools talking
to the same underlying model are talking to each other.

**The takeaway:** Don't assume Claude products share context. You are the connective
tissue. Carry context manually between tools, sessions, and conversations — or accept
that each Claude is working with an incomplete picture.

---

## 27. Sensitive information diffuses through documentation silently.

Any piece of information you intend to keep internal — confidential feature names,
unreleased product terminology, proprietary business logic, internal code names — will
spread through your documentation ecosystem faster than you track it. It gets copied
from requirements into UAT docs, from UAT docs into JIRA tickets, from tickets into
test data files, from test data into personas, from personas into rotating copy examples.
Each copy feels justified in isolation. The aggregate is a leak.

The mechanism is mundane: documentation is written by referencing other documentation.
No one thinks "I should hide this" because no one thinks "this is somewhere it shouldn't
be." The spread is invisible while it's happening.

The fix is not vigilance — it's systematic auditing. Before any public release, grep the
entire repository for the sensitive terms, not just the files you think you touched. Grep
is not optional. Memory of "where I put it" is not sufficient. The spread will always
reach files you did not expect.

**The takeaway:** Sensitive information is never in just one place. Grep for it across
the whole repo before any release. Anything you didn't explicitly grep for, assume
has spread.

---

## 28. The tool enforcing a rule can itself violate the rule.

Documentation that explains how to catch a problem can contain the problem. A checklist
for removing sensitive terms can use those terms in its examples. A linter that blocks
a pattern can have that pattern in its comments. A sanitization script's own documentation
can include the content it's designed to remove.

This is a blind spot that manual review rarely catches because reviewers look at the
content being reviewed, not at the review instructions themselves. The enforcement layer
sits outside the frame.

The fix: audit the meta-level first. When you build a tool, policy, or process to enforce
a rule, the first thing you check is whether the tool itself complies. Does the "how to
comply" doc comply? Does the linter config pass its own linter? Does the example in the
checklist follow the checklist?

**The takeaway:** Whatever rule you're enforcing — check that the enforcement
documentation follows the rule first. The meta-level is the last place anyone looks,
which is exactly why it needs to be the first.

---

## 29. Manual copies of truth diverge. Always.

Any time the same fact exists in two places maintained separately — a README and a wiki,
a source document and a published copy, a config file and its documentation — they will
drift apart. Not because anyone is careless. Because maintenance attention is finite and
the second copy always feels less urgent than the original.

The drift is usually small at first: a version number that didn't get updated, a count
that changed but only in one place, a term that was renamed in the code but not in the
docs. Each gap is minor. They accumulate into contradiction, and contradiction destroys
trust in both copies.

The structural fix beats the discipline fix every time: one source of truth plus a
transformation step — a sync script, a template, a generated output — beats asking
humans to maintain two copies in parallel. If the sync is automated, both copies stay
current by construction. If it isn't, they will diverge by default.

When automation isn't feasible, at minimum make the dependency explicit. The secondary
copy should say "generated from X" or "must be updated when X changes." Invisible
dependencies are how drift becomes invisible.

**The takeaway:** If the same fact lives in two places, either automate the sync or
accept that they will eventually contradict each other. There is no third option.

---

## 30. Session compression is lossy — externalize state immediately.

Long Claude Code sessions eventually hit their context window. When that happens, the
session is summarized — and the summary is always an approximation. Nuance disappears.
Partially completed work collapses into "done." A decision that took twenty exchanges
to reach becomes a single sentence. Concerns raised mid-session but not yet resolved
simply don't make it into the summary.

The same happens when starting a fresh session with a MEMORY.md bridge: the bridge
captures what was deliberately written to it, not everything that happened.

The failure mode: you rely on the session to remember something important — a decision
made, a caveat noted, a piece of work left half-done — and the session ends before it's
externalized. The next session starts with an incomplete picture and doesn't know it.

The fix is a timing change, not a memory improvement. Write decisions to files the moment
they're made, not at the end of the session. "I'll capture that at the end" is how things
get lost — the end of the session is exactly when compression is imminent and attention
is lowest.

This is distinct from lesson #15 (MEMORY.md as session bridge) — that's about what to
maintain persistently. This is about when: immediately, not later.

**The takeaway:** If a decision or current state matters, write it to a file before the
next message. The session end is the worst time to externalize — it's when compression
is imminent and context is most at risk.

---

## Meta-lesson: The workflow IS the product.

None of these lessons are about a specific framework or language. They're about the
*process* of building software with an AI collaborator. The stale branch rule, the small
PR discipline, the "stop" instruction, the editorial pass – these are workflow patterns
that emerged from real collaboration.

The codebase is better because of these lessons. But more importantly, the *way we work*
is better. Every friction point became a rule. Every rule became a habit. And the habits
compound – each session is smoother than the last.

That's the real lesson: working with Claude Code isn't about prompting. It's about building
a shared workflow that gets better over time.

---

## Lessons Acknowledged

These aren't lessons learned the hard way – they're realities we see clearly and are
choosing to face. The difference between naivety and calculated risk.

### 1. Single-repo, single-owner velocity doesn't scale linearly.

Rapid prototyping speed comes from zero coordination overhead. Multi-team, multi-repo
production requires architectural boundaries, shared contracts, and CI discipline that
don't exist yet. Patina intentionally avoids this complexity to maximize learning
speed – but the migration plan needs to account for it.

### 2. Environment-to-production is a different discipline.

A environment validates UX, business rules, and design language. Production validates
performance, security, accessibility at scale, and organizational adoption. The gap is
well understood and neither trivial nor surprising – it's the expected cost of doing
validation first.

### 3. The revenue funnel justifies the investment.

Every dollar earned online passes through checkout. Small conversion improvements compound
across multiple brands and billions in annual revenue. The question isn't whether to
invest – it's whether to invest informed or uninformed.
