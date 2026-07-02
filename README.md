# /docs — Evidence-First Documentation Skill for Claude Code

A Claude Code skill that writes and maintains project documentation — session logs, feature docs, architecture docs, decision records, and ideation docs — grounded in the actual codebase, not vibes.

Every claim cites a file and line. Every doc includes a diagram. Feature and architecture docs stay current across sessions instead of accumulating as stale one-off notes.

See [examples/session-log-example.md](examples/session-log-example.md) and [examples/feature-doc-example.md](examples/feature-doc-example.md) for real output.

## Why

Most AI-generated documentation drifts from the truth the moment the code changes, or invents details that sound plausible but were never verified. This skill enforces a "find it, cite it, then write it" sequence, and marks anything it couldn't verify instead of guessing. Full behavior spec, including the discipline this is built on, is in [SKILL.md](SKILL.md).

## Repo Layout

```
docs-skill/
├── SKILL.md                        entry point Claude reads first — mode table + core rules
├── templates/
│   ├── session-log.md              read only when producing a session log
│   ├── feature.md                  read only when producing a feature doc
│   ├── architecture.md
│   ├── decision.md
│   ├── ideation.md
│   └── DOC_STANDARD.default.md     bootstrap template for projects with no doc standard yet
├── reference/
│   ├── doc-standard-guide.md       full detection/bootstrap procedure
│   ├── frontmatter.md              default frontmatter schema
│   └── mermaid-patterns.md         diagram conventions
└── examples/                       real generated output, for evaluating before you install
```

`SKILL.md` stays small on purpose — Claude reads it first, then pulls in exactly the template or reference file the current task needs, not all of them every time.

## What it does

- **Session logs** — thin, point-in-time record of what happened in a work session
- **Feature docs** — living reference for a system, updated in place with a changelog
- **Architecture docs** — system-level overview, same living-doc treatment as feature docs
- **Decision records (ADRs)** — immutable, context + options + rationale, superseded rather than edited
- **Ideation docs** — snapshot of an exploration or brainstorm

It also adapts to *your* project instead of forcing its own taxonomy: if your project already has a `docs/DOC_STANDARD.md` (or `protocol/DOC_STANDARD.md`), it reads that and uses your types, directories, and frontmatter fields. If your project has no docs at all yet, it offers to generate a starter standard from [templates/DOC_STANDARD.default.md](templates/DOC_STANDARD.default.md), which you're free to edit — the skill re-reads it fresh every time it runs.

## Prerequisites

[Claude Code](https://claude.com/claude-code) installed and working.

## Install

**Option 1 — copy it in (fastest, no versioning):**

```bash
git clone <this-repo-url> /tmp/docs-skill
cp -r /tmp/docs-skill/SKILL.md /tmp/docs-skill/templates /tmp/docs-skill/reference ~/.claude/skills/docs/
```

Restart Claude Code (or start a new session). `/docs` is now available in every project.

**Option 2 — install as a plugin (versioned, shareable):**

```
/plugin install <this-repo-url>
```

Invokes as `/docs:docs`. When this repo's `version` in `.claude-plugin/plugin.json` bumps, you'll get an update notification via `/plugin update`.

## Usage

```
/docs                          → auto-detects the right mode from recent git history, confirms with you
/docs session                  → log what happened in this session
/docs feature knox-vision      → create or update a living feature doc
/docs architecture pioneer-mesh → create or update a system-level doc
/docs decision bridge-routing  → record an immutable decision (ADR)
/docs ideation ambient-agent   → capture a brainstorm snapshot
```

Or just say it naturally: "document this session," "create a feature doc for X," "record this decision."

## Extending the taxonomy

No subcommand for adding a document type — `DOC_STANDARD.md` is plain markdown. Add a row to its Document Types table and the skill picks it up on the next run. See the "Adding a Type" section in [templates/DOC_STANDARD.default.md](templates/DOC_STANDARD.default.md).

## Testing

`evals/evals.json` defines 3 real evals, run and independently graded against actual output — 16/17 expectations passed. What's verified vs. still untested (cross-model behavior, multi-session drift, the confirmation-gate in a live multi-turn session) is stated plainly in [TESTING.md](TESTING.md).

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

MIT — see [LICENSE](LICENSE).
