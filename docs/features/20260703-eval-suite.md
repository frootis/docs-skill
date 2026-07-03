---
title: "Eval Suite"
type: feature
date: 2026-07-03
author: Kurt Miller + Claude (Fable 5)
status: active
confidence: verified
tags: [evals, testing, fixtures]
related:
  - docs/sessions/20260703-release-prep.md
---

## What This Is

A reproducible eval suite for the `/docs` skill: 4 evals with ground-truth expectations, run against real git repos rebuilt on demand from fixture trees committed to this repo. Anyone who clones the repo can re-run the suite — results aren't taken on faith.

## Architecture

```mermaid
flowchart LR
    A["evals/fixtures/*<br/>(commit-N trees)"] -->|"setup-fixtures.sh"| B["evals/run/*<br/>(real git repos, gitignored)"]
    C["evals/evals.json<br/>(prompts + expectations)"] --> D[Executor agent]
    B --> D
    D -->|"writes docs, commits"| B
    B --> E["Grader: checks expectations<br/>against files + git history"]
    C --> E
    E --> F[TESTING.md results]
%% Generated 2026-07-03 from: evals/setup-fixtures.sh, evals/evals.json, evals/README.md
```

## Key Components

### evals/evals.json
- **Location:** `evals/evals.json`
- **Purpose:** Defines the 4 evals — prompt, fixture, expected output, and per-eval expectations. Evals begin at `evals/evals.json:6`, `:21`, `:35`, `:51`.
- **Key details:** Expectations assert on ground truth (files created, frontmatter fields, git commits), so a plausible-but-fabricated transcript can't pass. Eval 3's fixture contains a deliberately false docstring (`evals/fixtures/respect-custom-standard/commit-1/billing.py:9` claims exponential backoff; the loop has no delay) and the eval requires the generated doc to document the code, not the docstring.

### evals/fixtures/*
- **Location:** `evals/fixtures/<name>/commit-N/`
- **Purpose:** Each fixture is a sequence of `commit-N/` directories; each contains a `MESSAGE` file (the commit message) plus the files that change in that commit.
- **Key details:** Storing fixtures as trees rather than nested git repos is what makes them committable — a `.git` directory can't live inside another repo.

### evals/setup-fixtures.sh
- **Location:** `evals/setup-fixtures.sh` (loop over fixtures at `:13`, commit replay at `:21-24`)
- **Purpose:** Materializes each tree into a real git repo under `evals/run/` (gitignored) by overlaying each `commit-N/` in order — `rsync` excluding `MESSAGE` (`evals/setup-fixtures.sh:22`), then `git add -A` and commit.

### evals/README.md
- **Location:** `evals/README.md`
- **Purpose:** The run procedure — build fixtures, execute with a fresh agent that knows nothing of this repo's history, grade every expectation against the fixture repo's files and git history rather than the executor's transcript.

### TESTING.md
- **Location:** `TESTING.md` (results table ending at `TESTING.md:18`, confirmation caveat at `TESTING.md:22`)
- **Purpose:** The honest record — latest results (24/24 on 2026-07-03), grading method, and what remains untested.

## How to Use

```bash
cd evals && ./setup-fixtures.sh     # builds evals/run/<fixture> repos
```

Then per eval: give a fresh agent the fixture repo as working directory, point it at `SKILL.md`, hand it the eval's `prompt` — nothing else. Grade each expectation against the resulting files and git history.

## Known Issues

- The "asked before generating" expectation in `bootstrap-fresh-project` can only be graded from the executor transcript, since a one-shot agent can't pause for a live reply (`TESTING.md:22`). Verified live in a multi-turn session on 2026-07-03; a fresh-session run by an unprimed judge is still worthwhile.
- Some expectations rely on grader judgment ("not generic placeholder text") rather than a mechanical check.
- All runs so far used one model family — no cross-model results.

## Changelog

### 2026-07-03
- Initial feature doc
- Suite state: 4 evals, fixtures committed and reproducible, latest run 24/24
