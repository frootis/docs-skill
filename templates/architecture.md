# Mode: Architecture Doc

**Purpose:** System-level documentation for a project or major subsystem. Follows Arc42 structure where applicable.

**When:** Asked to "document the architecture," or a project needs a system-level overview.

**File:** `docs/architecture/YYYYMMDD-name.md` (date prefix is creation date, kebab-case slug)

**Create vs Update:** Same logic as feature docs (see [feature.md](feature.md)) — search by slug ignoring date prefix, create with today's date if new, update in place if existing, ask if the glob matches more than one file.

**Template:**

```markdown
---
title: "[System] Architecture"
type: architecture
date: YYYY-MM-DD
author: [author] + Claude ([Model])
status: active
confidence: verified | partial | draft
tags: []
related: []
---

## Overview

[What this system is, its purpose, key constraints.]

## System Diagram

[Mermaid flowchart — the big picture. All major components and how they connect.]

## Components

### [Component Name]
- **Type:** [Service / Library / Database / External API]
- **Location:** `path/to/code`
- **Responsibility:** [What it owns]
- **Depends on:** [Other components]
- **Depended on by:** [What uses it]

## Data Flow

[Mermaid sequence diagram showing a typical request/operation flowing through the system.]

## Infrastructure

[Where things run — machines, services, ports, networks.]

| Component | Runs On | Port | Notes |
|-----------|---------|------|-------|
| [Name] | [Machine/Service] | [Port] | [Notes] |

## Security

[Auth model, secrets management, network boundaries. Redact sensitive values.]

## Decisions

[Link to ADRs in `docs/decisions/` or summarize key architectural decisions inline.]

## Changelog

### YYYY-MM-DD
- Initial architecture doc
```
