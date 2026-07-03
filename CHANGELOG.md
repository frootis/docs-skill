# Changelog

All notable changes to this skill are documented here. Format loosely follows [Keep a Changelog](https://keepachangelog.com/).

## 1.2.0 — 2026-07-03

### Fixed
- Both README install paths, verified end-to-end: the copy install now includes the `mkdir -p` it was missing (the `cp` failed on a fresh machine), and the plugin path uses the documented two-step marketplace flow — `.claude-plugin/marketplace.json` added and validated with `claude plugin validate`, since `/plugin install <url>` is not a supported command.
- The post-write git commit uses the pathspec form (`git commit -m "..." -- docs/[path]`), so it can no longer sweep a user's unrelated staged files into the docs commit. Behavior verified in a scratch repo.
- Removed author-specific references (Guide-Frame, Knox) from executable instructions; principles are now stated directly. Neutral example slugs in the README.
- Templates no longer prefill `confidence: verified` — the field is a choice (`verified | partial | draft`) so the strongest value has to be earned, not defaulted.
- Correction: the 1.1.0 entry below originally claimed the `name: docs` frontmatter field was removed. It never was — and it should stay, since the plugin-root SKILL.md layout uses `name` for the invocation name. The false bullet has been deleted.

### Added
- Committed, reproducible eval fixtures (`evals/fixtures/*` + `evals/setup-fixtures.sh` + `evals/README.md`) — anyone can now rebuild the fixture repos and re-run the suite, instead of taking the results on faith.
- Eval 4 (`update-living-feature-doc`): exercises the create-vs-update path for living docs — slug match ignoring the date prefix, update in place, changelog append, no duplicate file.
- Eval 3 now asserts the evidence-first discipline directly: the fixture's `billing.py` docstring falsely claims exponential backoff, and the generated doc must document the code's actual behavior, not the docstring's.
- Doc Standard precedence spec in `reference/doc-standard-guide.md`: the project standard wins per-axis (including mutability), fallback to defaults is per-section, template matching is by exact type name with an optional Template column.
- A rule to take today's date from `date +%Y-%m-%d` instead of assuming it.

### Changed
- README rewritten to lead with the evidence-first discipline and working install instructions.
- All 4 evals re-run against the committed fixtures — results and caveats in `TESTING.md`.

## 1.1.1 — 2026-07-02

### Added
- `evals/evals.json`: 3 real evals following `skill-creator`'s executor/grader methodology, run against independent subagents (no knowledge of this repo's development) and 3 real fixture git repos, graded by separate subagents that independently re-verified every claim against actual files and git history. Result: 16/17 expectations passed (94%); the one non-pass traced to a test-harness limitation (a one-shot eval can't verify an interactive confirmation step), not a defect in the skill. Full results and caveats in `TESTING.md`.

## 1.1.0 — 2026-07-02

### Changed
- Split the ~500-line monolithic `SKILL.md` into a slim router (~70 lines) plus on-demand `templates/*.md` (one per mode) and `reference/*.md` (Doc Standard detection, frontmatter, Mermaid conventions) — real progressive disclosure instead of loading every mode's template on every invocation.
- Rewrote the `description` frontmatter field: was a bullet-list of one user's trigger phrases, now describes function and generic use-context so it triggers reliably for anyone, not just its original author.

### Added
- Guardrails for two real edge cases found in testing: no-git-repo projects (auto-detect and the post-write commit step both degrade gracefully instead of assuming git exists), and ambiguous glob matches when updating a living doc (asks which file is canonical instead of guessing).
- A second worked example (`examples/feature-doc-example.md`) showing the living-doc update-in-place + changelog pattern, alongside the existing session-log example.
- A one-sentence rationale for the Mermaid-diagram requirement in SKILL.md, and an explicit iterate-on-failure instruction on the Quality Checklist (fix the gap or mark it, don't hand back a doc with a silent known issue).
- `TESTING.md`: what's actually been manually verified (3 scenarios), what hasn't (no automated eval suite, no cross-model testing), and known limitations stated as design decisions rather than left implicit.
- This changelog.

## 1.0.0 — 2026-07-02

Initial packaged release.

### Added
- 5 built-in doc modes: session, feature, architecture, decision, ideation.
- Evidence-first discipline (find → cite `file:line` → write; confidence markers for unverified/stale claims).
- Doc Standard mechanism: reads a project's own `DOC_STANDARD.md` if one exists (type taxonomy, frontmatter, naming convention), infers from existing `docs/` structure if one doesn't, or bootstraps a starter standard for a brand-new project from `templates/DOC_STANDARD.default.md`.
- Optional "Key Learnings" section in session logs, with an offer (never automatic) to save generalizable patterns to Claude Code's built-in auto-memory or a project's `memory/learnings.md`.
- README, MIT license, `.claude-plugin/plugin.json` manifest, and a real example output.
