---
name: docs
description: "Generates and maintains project documentation: session logs, feature docs, architecture docs, decision records, and ideation docs. Adapts to a project's own documentation standard if one exists, or bootstraps one if it doesn't. Use when documenting a work session, capturing a feature or system for future reference, recording an architectural decision, or writing up an exploration."
user-invocable: true
---

# /docs — Project Documentation System

Evidence-first documentation that stays current. Creates new docs or updates existing ones. Every claim cites code. Every doc includes a Mermaid diagram, because a diagram catches a structural claim a sentence can hide — a component with no incoming arrow, a step that isn't actually reachable. The body always reflects current state; the changelog captures history.

## Modes

These 5 are the built-in defaults. A project's own doc standard (see below) can add more.

| Mode | Command | Creates/Updates | Location | Template |
|------|---------|-----------------|----------|----------|
| **session** | `/docs session [slug]` | Always creates new | `docs/sessions/YYYYMMDD-slug.md` | [templates/session-log.md](templates/session-log.md) |
| **feature** | `/docs feature [name]` | Creates or updates | `docs/features/YYYYMMDD-name.md` | [templates/feature.md](templates/feature.md) |
| **architecture** | `/docs architecture [name]` | Creates or updates | `docs/architecture/YYYYMMDD-name.md` | [templates/architecture.md](templates/architecture.md) |
| **decision** | `/docs decision [topic]` | Always creates new | `docs/decisions/YYYYMMDD-topic.md` | [templates/decision.md](templates/decision.md) |
| **ideation** | `/docs ideation [topic]` | Always creates new | `docs/ideation/YYYYMMDD-topic.md` | [templates/ideation.md](templates/ideation.md) |

Read only the template file for the mode being produced — each is self-contained (Purpose, When, File naming, Steps, the markdown Template, and mode-specific Rules).

File names and frontmatter dates use today's real date — get it from `date +%Y-%m-%d`, never assume it.

When invoked without a mode (`/docs` or "document this"), detect the right one:

1. If this is a git repo, run `git log --oneline -20` and `git diff --stat HEAD~5 HEAD` to see what happened. If it isn't (no commits yet, or a non-git project), skip straight to asking what was worked on.
2. New files/systems created → suggest **feature** doc + **session** log
3. Only modifications to existing code → suggest **session** log
4. No commits, just discussion → suggest **ideation** doc
5. Discussion involved choosing between approaches → suggest **decision** doc
6. **Always confirm the mode before proceeding**

## Project Location

Docs go in the current project's `docs/` directory. If ambiguous (e.g. working in global `~/.claude/` config), ask which project should own the doc.

## Doc Standard

Every project has an implicit or explicit doc standard — its document types, directories, and required frontmatter. Check for one before writing anything; full detection and bootstrap procedure is in [reference/doc-standard-guide.md](reference/doc-standard-guide.md).

Short version: look for `docs/DOC_STANDARD.md`, `protocol/DOC_STANDARD.md`, or `.docs-standard.md`. Found one → use its rules instead of the defaults below. None found but `docs/` has existing structure → infer for this one doc, ask before making it permanent. None found and no `docs/` at all → offer to bootstrap one from [templates/DOC_STANDARD.default.md](templates/DOC_STANDARD.default.md).

## Evidence-First Discipline

The core principle. For every claim: **find** the code, config, or output that supports it; **cite** it (`file:line` or `file:line-line`); **write** the documentation grounded in that evidence. Never think → write → hope there's evidence.

Confidence markers: no marker = verified in code. `⚠️ UNVERIFIED` = reasonable inference, not confirmed. `⚠️ STALE` = doc says X, code now shows Y. Can't find evidence → write `NOT FOUND` and move on. An honest gap beats a fabricated claim.

## Frontmatter and Diagrams

Default frontmatter schema: [reference/frontmatter.md](reference/frontmatter.md). Mermaid diagram type per mode, generation-comment convention, and label-escaping rules: [reference/mermaid-patterns.md](reference/mermaid-patterns.md). Both are defaults only — a project's own doc standard overrides frontmatter fields.

## After Writing Any Doc

1. If this is a git repo: `git add docs/[path]`, then `git commit -m "docs: [brief description]" -- docs/[path]`. The pathspec form commits only the doc — anything else the user has staged stays staged and untouched. If it isn't a git repo, say so and leave the file on disk — don't fail the whole operation over a missing commit.
2. If a feature doc was created or updated, mention it in the session log.
3. If a decision was recorded, link to it from related feature/architecture docs.

## Quality Checklist

Before finishing any doc:
- [ ] Checked for a project `DOC_STANDARD.md` and followed it (or used defaults if none exists)
- [ ] Frontmatter is complete (all fields filled)
- [ ] At least one Mermaid diagram included
- [ ] File citations for technical claims (`file:line`)
- [ ] No unverified claims without a `⚠️ UNVERIFIED` marker
- [ ] Changelog entry added (for feature/architecture updates)
- [ ] Related docs linked in frontmatter
- [ ] Git committed (if applicable)

If a doc fails any of these, fix it before finishing — re-read the relevant source, correct the section, re-check. Don't hand back a doc with a known gap and a note about it; the gap either gets fixed or gets an explicit `⚠️ UNVERIFIED`/`⚠️ STALE` marker and a stated reason.
