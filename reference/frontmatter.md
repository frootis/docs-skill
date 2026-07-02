# Frontmatter Standard (Default)

Used only when the project has no `DOC_STANDARD.md` of its own — see [doc-standard-guide.md](doc-standard-guide.md). Every doc starts with this YAML frontmatter:

```yaml
---
title: [Descriptive Title]
type: session | feature | architecture | decision | ideation
date: YYYY-MM-DD
author: [Author Name] + Claude ([Model])
status: active | draft | archived | superseded
confidence: verified | partial | draft
tags: [topic, domain, project]
related:
  - docs/features/related-feature.md
  - docs/decisions/related-decision.md
---
```

| Field | Required | Description |
|-------|----------|-------------|
| `title` | yes | No dates in the title — that's what `date` is for. |
| `type` | yes | One of the 5 built-in modes, or a type from the project's own `DOC_STANDARD.md`. |
| `date` | yes | Creation date for living docs (feature/architecture); event date for snapshots (session/decision/ideation). |
| `author` | yes | Include the AI if co-authored. |
| `status` | yes | `active`, `draft`, `archived`, or `superseded`. |
| `confidence` | yes | `verified` (seen in code), `partial`, or `draft`. |
| `tags` | yes | Lowercase, hyphenated. |
| `related` | no | Paths to related docs. |
