# Testing

What's actually been verified, and what hasn't — stated plainly rather than implied.

## What's been tested

Three scenarios were manually walked through against the Doc Standard logic during development (2026-07-02), by following SKILL.md's instructions by hand against real and throwaway projects:

1. **Bootstrap, fresh project** — a scratch project with no `docs/` and no standard file. Verified the skill correctly identifies this case and produces a working `docs/DOC_STANDARD.md` from `templates/DOC_STANDARD.default.md`, with the project name substituted into the title. Result: pass.

2. **Existing standard file** — a real project with its own `protocol/DOC_STANDARD.md` (different type names, extra frontmatter fields, and a naming-convention exception for undated living docs). This run caught a real gap: the first version of the Doc Standard logic only deferred to the found file's "Document Types" and "Required Frontmatter" sections, silently ignoring its "Naming Convention" section. Fixed in commit `c8f29da`.

3. **No standard file, existing but mismatched directory structure** — a real project with an audience-tiered `docs/` layout (`creator/`, `developer/`, `admin/`, `architecture/` — organized by *who reads it*, not *what kind of doc it is*). Confirmed the "ask before formalizing an inference" guard prevents the skill from generating an incorrect `DOC_STANDARD.md` by force-fitting an audience axis into a type-taxonomy table. Documented as a known limitation below rather than a bug — this skill doesn't support audience-tiered doc systems, and won't guess at one.

## What hasn't been tested

- **No automated eval suite.** These three scenarios were run once, by hand, by the person who wrote the logic being tested. There's no repeatable eval harness and no held-out test cases written by someone other than the author.
- **No cross-model verification.** Behavior hasn't been confirmed across Haiku, Sonnet, and Opus specifically — only whatever model authored and reviewed this repo. A smaller model may follow the Doc Standard's multi-branch detection logic less reliably; that's untested.
- **No multi-session drift testing.** The create-vs-update logic for feature/architecture docs (slug-match ignoring date prefix) hasn't been exercised across many repeated updates to the same doc over time, only described and reasoned through.

## Known limitations (by design, not oversight)

- **Audience-tiered doc systems aren't supported.** A project organized by reading level (CTO / admin / developer / end-user, à la Guide-Frame) uses a different taxonomy axis than this skill's type-based model. The skill won't force a wrong mapping — it asks — but it also won't generate a correct one on its own.
- **No validation that a project's custom `DOC_STANDARD.md` is well-formed.** If a project's standard file has a malformed or ambiguous Document Types table, the skill's behavior depends on how well it can parse the intent, not on any schema check.
