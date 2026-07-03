# Billing Service — Documentation Standard

How docs in this project are written, named, and organized.

## Required Frontmatter

Every markdown file in `docs/` starts with:

```yaml
---
title: Short descriptive title
type: guide | runbook | incident
owner: team or person responsible
status: active | draft | archived
tags: [topic]
---
```

| Field | Required | Description |
|-------|----------|-------------|
| `title` | yes | What this doc is about. |
| `type` | yes | One of the types below. |
| `owner` | yes | Who keeps this doc current. |
| `status` | yes | `active`, `draft`, or `archived`. |
| `tags` | yes | Lowercase topic labels. |

## Document Types

| Type | Directory | Mutability | When to Use |
|------|-----------|-----------|-------------|
| `guide` | `docs/guides/` | Living — updated in place | Reference for a reusable subsystem other engineers need to understand. |
| `runbook` | `docs/runbooks/` | Living — updated in place | Operational procedure, step by step. |
| `incident` | `docs/incidents/` | Snapshot — never updated | Post-incident writeup. |

## Naming Convention

Guides and runbooks: `kebab-case-title.md` — no date prefix; these are living docs.
Incidents: `YYYYMMDD-kebab-case-title.md` — dated snapshots.
