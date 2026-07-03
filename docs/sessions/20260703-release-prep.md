---
title: "docs-skill — Release Prep from Production Review"
type: session
date: 2026-07-03
author: Kurt Miller + Claude (Fable 5)
status: active
confidence: verified
tags: [release, evals, packaging]
related:
  - docs/features/20260703-eval-suite.md
---

## What This Session Accomplished

Took the repo from a 7/10 production review to release-ready 1.2.0: fixed both broken install paths (verified end-to-end), committed reproducible eval fixtures and re-ran all 4 evals at 24/24, corrected a false CHANGELOG claim, removed author-specific references from executable instructions, and repositioned the README around the evidence-first discipline. The live install at `~/.claude/skills/docs/` was synced from the old 518-line monolith to the packaged version.

## Diagram

```mermaid
flowchart LR
    A[Production review findings] --> B["Skill/template fixes (238388f)"]
    A --> C["Fixture trees + eval 4 (36cf092)"]
    C --> D["4 executor agents vs evals/run/*"]
    D --> E["Graded vs ground truth: 24/24 (09694ce)"]
    A --> F["Install paths + marketplace.json (0ec08de)"]
%% Generated 2026-07-03 from: git log release-prep, TESTING.md
```

## Features Touched

- [Eval Suite](../features/20260703-eval-suite.md) — created (new feature doc): fixtures now committed (`evals/fixtures/*`), materialized by `evals/setup-fixtures.sh`, 4th eval added for the update-in-place path (`evals/evals.json:51`).

## Commits

| Hash | Message |
|------|---------|
| 238388f | fix: release-readiness edits from production review |
| 36cf092 | test: committed, reproducible eval fixtures + 4th eval |
| 0ec08de | package: working install paths, self-marketplace, README repositioned, 1.2.0 |
| 09694ce | test: 24/24 — all 4 evals run and graded against committed fixtures |

## Key Decisions

- **The repo is its own plugin marketplace** — `.claude-plugin/marketplace.json` with `source: "./"` (`.claude-plugin/marketplace.json:10`), because `/plugin install <url>` is not a supported command; install is the documented two-step marketplace flow. Validated with `claude plugin validate .`.
- **Superseded the old 16/17 eval result rather than defending it** — its fixtures were never committed, making it unfalsifiable; the suite was rebuilt from committed trees and fully re-run (`TESTING.md:18`).

## Key Learnings

- **Pathspec commits protect user state in tool-driven workflows**: `git commit -m "..." -- <path>` commits only that path and leaves everything else staged — verified in a scratch repo before writing it into SKILL.md (`SKILL.md:58`). Any skill that auto-commits should use this form. — *Confidence: 9/10*

## What's Next

- [ ] Replace `<this-repo-url>` / `<github-owner>` placeholders in README before pushing to GitHub
- [ ] Fresh-session confirmation-gate run by an unprimed judge (the gate fired live this session — mode confirmation and bootstrap offer, both answered mid-task)
- [ ] Decide on a public repo name before the URL is public
- [ ] Merge `release-prep` to main and push

## Blockers

None.
