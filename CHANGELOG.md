# Changelog

All notable changes to this skill are documented here. Format loosely follows [Keep a Changelog](https://keepachangelog.com/).

## 1.1.1 — 2026-07-02

### Added
- `evals/evals.json`: 3 real evals following `skill-creator`'s executor/grader methodology, run against independent subagents (no knowledge of this repo's development) and 3 real fixture git repos, graded by separate subagents that independently re-verified every claim against actual files and git history. Result: 16/17 expectations passed (94%); the one non-pass traced to a test-harness limitation (a one-shot eval can't verify an interactive confirmation step), not a defect in the skill. Full results and caveats in `TESTING.md`.

## 1.1.0 — 2026-07-02

### Changed
- Split the ~500-line monolithic `SKILL.md` into a slim router (~70 lines) plus on-demand `templates/*.md` (one per mode) and `reference/*.md` (Doc Standard detection, frontmatter, Mermaid conventions) — real progressive disclosure instead of loading every mode's template on every invocation.
- Rewrote the `description` frontmatter field: was a bullet-list of one user's trigger phrases, now describes function and generic use-context so it triggers reliably for anyone, not just its original author.
- Removed the redundant `name: docs` field (already implied by the skill's folder name).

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
