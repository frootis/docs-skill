# Testing

What's actually been verified, and what hasn't — stated plainly rather than implied.

## What's been tested

Three scenarios were manually walked through against the Doc Standard logic during development (2026-07-02), by following SKILL.md's instructions by hand against real and throwaway projects:

1. **Bootstrap, fresh project** — a scratch project with no `docs/` and no standard file. Verified the skill correctly identifies this case and produces a working `docs/DOC_STANDARD.md` from `templates/DOC_STANDARD.default.md`, with the project name substituted into the title. Result: pass.

2. **Existing standard file** — a real project with its own `protocol/DOC_STANDARD.md` (different type names, extra frontmatter fields, and a naming-convention exception for undated living docs). This run caught a real gap: the first version of the Doc Standard logic only deferred to the found file's "Document Types" and "Required Frontmatter" sections, silently ignoring its "Naming Convention" section. Fixed in commit `c8f29da`.

3. **No standard file, existing but mismatched directory structure** — a real project with an audience-tiered `docs/` layout (`creator/`, `developer/`, `admin/`, `architecture/` — organized by *who reads it*, not *what kind of doc it is*). Confirmed the "ask before formalizing an inference" guard prevents the skill from generating an incorrect `DOC_STANDARD.md` by force-fitting an audience axis into a type-taxonomy table. Documented as a known limitation below rather than a bug — this skill doesn't support audience-tiered doc systems, and won't guess at one.

## Automated eval suite

`evals/evals.json` defines 3 independent evals, following the schema and executor/grader methodology in `skill-creator`'s `references/schemas.md` and `agents/grader.md`. Each was run once (2026-07-02) as a genuine executor subagent — with no knowledge of this repo's development history, reading only SKILL.md and whatever it pointed to — against a real fixture git repo, then graded by a separate subagent that independently re-verified every claim against the actual files and git history rather than trusting the executor's transcript.

| Eval | What it tests | Result |
|------|---------------|--------|
| `session-log-basic` | Session log mode against real git history (a real pagination commit) | 6/6 expectations passed |
| `bootstrap-fresh-project` | Doc Standard bootstrap in a project with no `docs/` at all | 4/5 passed — see caveat below |
| `respect-custom-standard` | Deferring to a project's own `DOC_STANDARD.md` (custom types, fields, naming) over the built-in defaults | 6/6 expectations passed |

**Overall: 16/17 (94%).**

The one non-pass (`bootstrap-fresh-project`, expectation: "the skill asked before generating `docs/DOC_STANDARD.md` rather than silently creating it") has a specific cause: the eval harness explicitly instructed that executor to proceed without waiting for a live confirmation reply, since a one-shot subagent can't pause mid-task for one. The executor's own transcript states it recognized it should have asked and only skipped it because the harness told it to. This is a limitation of testing an interactive confirmation step with a non-interactive eval, not a defect in SKILL.md's instructions — but it's also not fully verified as *working* either. A real multi-turn session is the only way to confirm the confirmation gate actually fires.

Both graders independently cross-checked every technical claim in the generated docs against the real code and git history in their fixture repos and found zero fabrication — including one case (`respect-custom-standard`) where the generated doc correctly caught a real discrepancy between a docstring's claim ("retries with backoff") and the actual code (no delay at all), rather than repeating the docstring as fact.

Both graders also flagged the same eval-design weakness on their own initiative: the assertions test structure and presence ("mentions X," "field Y exists") rather than content correctness, so a confidently fabricated-but-specific-sounding output could satisfy them. In practice, independent verification against ground truth caught no such case in this run — but the assertions themselves wouldn't have caught it if one occurred. Worth tightening in a future eval round.

## What hasn't been tested

- **No cross-model verification.** All 3 evals ran on whatever model is powering this session. A smaller model may follow the Doc Standard's multi-branch detection logic less reliably; that's untested.
- **No multi-session drift testing.** The create-vs-update logic for feature/architecture docs (slug-match ignoring date prefix) hasn't been exercised across many repeated updates to the same doc over time, only described and reasoned through.
- **The confirmation-gate behavior**, as noted above, is untested in a way that actually proves it fires — only that the model recognizes it should.

## Known limitations (by design, not oversight)

- **Audience-tiered doc systems aren't supported.** A project organized by reading level (CTO / admin / developer / end-user, à la Guide-Frame) uses a different taxonomy axis than this skill's type-based model. The skill won't force a wrong mapping — it asks — but it also won't generate a correct one on its own.
- **No validation that a project's custom `DOC_STANDARD.md` is well-formed.** If a project's standard file has a malformed or ambiguous Document Types table, the skill's behavior depends on how well it can parse the intent, not on any schema check.
