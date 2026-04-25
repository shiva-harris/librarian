# Project Settings (Claude Code)

> Created: 2026-03-28 | Last updated: 2026-03-28 | v1.0.7.5

> How Claude Code is configured for this project — permissions, safety rails,
> and automated hooks that keep the workflow clean.

---

## What This Is

Claude Code uses a `.claude/settings.json` file per project to define what the
AI agent is allowed to do, what it's explicitly forbidden from doing, and what
automated checks run before key actions like commits and pushes. Think of it as
the project's operating agreement with its AI collaborator.

This document translates that JSON configuration into plain English.

---

## Permissions — What Claude Can Do

These are the tools and shell commands Claude is allowed to run without asking
for confirmation each time.

### File Operations

| Permission | What it does |
|-----------|-------------|
| **Edit** | Modify existing files (line-level edits, not full rewrites) |
| **Write** | Create new files or fully rewrite existing ones |

### Shell Commands

| Command | Purpose |
|---------|---------|
| `npm run *` | Run any npm script (dev server, build, preview) |
| `npm install *` | Install packages |
| `git *` | All git operations (commit, push, branch, status, log, diff) |
| `gh *` | GitHub CLI — create PRs, check PR status, list issues |
| `node *` | Run Node.js scripts (screenshot tool, test harness, generators) |
| `npx *` | Run npx commands (Vite, Playwright, etc.) |
| `python3 *` | Run Python scripts (PDF generation) |
| `ls`, `mkdir`, `cp`, `mv`, `rm` | Standard file system operations |
| `cat`, `head`, `tail`, `wc` | Read and inspect files |
| `find`, `sed`, `diff` | Search, transform, and compare files |
| `file`, `stat` | Inspect file metadata |
| `curl` | HTTP requests (API calls, downloads) |
| `echo` | Output text |
| `openssl` | Cryptographic operations (hashing, encoding) |

---

## Denied Commands — Hard Safety Rails

These commands are explicitly blocked. Claude cannot run them even if asked.

| Denied command | Why |
|---------------|-----|
| `git push --force origin main` | Force-pushing to main destroys commit history for all collaborators |
| `git push -f origin main` | Same as above (short flag variant) |
| `git reset --hard origin/main` on main | Discards all local changes on the primary branch |
| `rm -rf /` | Self-explanatory — would delete the entire filesystem |
| `rm -rf ~` | Would delete the user's entire home directory |
| `rm -rf .git` | Would destroy the repository's git history |

---

## Hooks — Automated Quality Gates

Hooks run automatically before specific actions. They catch mistakes that are
easy to make and painful to fix.

### Pre-Commit Hook: Stale Branch Detection

**Runs before:** Every `git commit`

**What it does:** Checks if the current branch already has a merged PR on GitHub.
If it does, the commit is blocked with:

> ❌ STALE BRANCH: branch-name has a merged PR. Create a fresh branch from origin/main.

**Why this exists:** When a PR is squash-merged on GitHub, the local branch's
history diverges from main. Continuing to commit on that branch creates conflicts
that are painful to untangle. This hook has prevented dozens of wasted PRs and
hours of branch spaghetti.

**The fix when it triggers:** Create a fresh branch from `origin/main`, re-stage
your changes there, and commit on the new branch.

### Pre-Push Hook: Doc Portal Sync Check

**Runs before:** Every `git push`

**What it does:** Runs the doc portal sync script (`docs/tools/sync-docs-portal.sh`)
and checks if any portal copies in `public/docs/md/` are stale. If they are, it
warns:

> ⚠️ Portal docs are stale after sync. Run npm run build to update.

**Why this exists:** The doc portal has its own copies of source documentation
(sanitized to remove Master's Bench references). When source docs change, the
portal copies need to stay in sync. This hook catches the drift before it ships.

---

## Dev Server Configuration

The `.claude/launch.json` file configures the dev server for preview tools:

| Setting | Value |
|---------|-------|
| **Server name** | `dev` |
| **Command** | `npx vite --port 5175` |
| **Port** | 5175 |
| **Runtime** | `/opt/homebrew/bin/npx` (Homebrew Node.js) |

This lets Claude start the Vite dev server and use browser preview tools to verify
visual changes without manual setup.

---

## What's NOT in Settings

Some project rules are enforced by convention (documented in `CLAUDE.md`) rather
than by settings.json:

- **Always work in the worktree** — not technically enforceable via settings, but
  the #1 rule for avoiding lost work
- **Version bump in 4 places** — checked by humans, not hooks
- **Documentation updates with every PR** — checklist-driven, not automated
- **No green on the site, no rounded corners in Patina** — design rules that
  live in CLAUDE.md and are enforced by code review

The settings file handles the *mechanical* safety — the things a machine can catch.
The CLAUDE.md handles the *judgment* safety — the things that require understanding
the project's values.
