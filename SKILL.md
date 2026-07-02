---
name: docs
description: "Project documentation system — session logs, feature docs, architecture docs, decision records, and ideation docs. Use when Kurt says: document this, log this session, create a feature doc, write up the architecture, record this decision, capture this idea, update the docs, or any variation of documenting work. Also triggers on /docs, /log-session, or 'let's document'. Creates new docs or updates existing ones with changelog tracking."
user-invocable: true
---

# /docs — Project Documentation System

Evidence-first documentation that stays current. Creates new docs or updates existing ones. Every claim cites code. Every doc includes a Mermaid diagram. The body always reflects current state; the changelog captures history.

## Modes

These are the 5 built-in types. A project's own `docs/DOC_STANDARD.md` (see Doc Standard below) can add more — this table is the default, not a ceiling.

| Mode | Command | Creates/Updates | Location |
|------|---------|-----------------|----------|
| **session** | `/docs session [slug]` | Always creates new | `docs/sessions/YYYYMMDD-slug.md` |
| **feature** | `/docs feature [name]` | Creates or updates | `docs/features/YYYYMMDD-name.md` |
| **architecture** | `/docs architecture [name]` | Creates or updates | `docs/architecture/YYYYMMDD-name.md` |
| **decision** | `/docs decision [topic]` | Always creates new | `docs/decisions/YYYYMMDD-topic.md` |
| **ideation** | `/docs ideation [topic]` | Always creates new | `docs/ideation/YYYYMMDD-topic.md` |

When invoked without a mode (`/docs` or "document this"), detect the right mode:

1. Run `git log --oneline -20` and `git diff --stat HEAD~5 HEAD` to see what happened
2. Check if new files/systems were created → suggest **feature** doc + **session** log
3. Check if only modifications to existing code → suggest **session** log
4. If no commits, just discussion → suggest **ideation** doc
5. If discussion involved choosing between approaches → suggest **decision** doc
6. **Always confirm the mode with Kurt before proceeding**

## Project Location

Docs are written to the **current project's** `docs/` directory. If the project context is ambiguous (e.g., working on global ~/.claude/ config), ask which project should own the doc.

## Doc Standard

Every project has an implicit or explicit **doc standard** — the document types, their directories, and required frontmatter. Before writing anything, find it. Re-read it fresh on every invocation; it's a living file, not something to cache or memorize.

1. Look for a standard file, in order: `docs/DOC_STANDARD.md`, `protocol/DOC_STANDARD.md`, `.docs-standard.md`.
2. **Found one** → read its "Document Types," "Required Frontmatter," and "Naming Convention" sections (names may vary slightly — read for intent, not exact headers). Use those type names, directories, frontmatter fields, and file-naming rules *instead of* this skill's defaults below — including any exceptions the project defines (e.g. a project that skips the date prefix for undated/living types). The defaults in this file only apply when no project standard exists.
3. **No standard file, but `docs/` already has subdirectories** (e.g. `guides/`, `runbooks/`, `postmortems/`) → infer the mapping for this one doc from what's already there. Don't silently turn that inference into a permanent policy — ask Kurt if he wants it formalized into a `DOC_STANDARD.md` (see #4).
4. **No standard file, no `docs/` directory at all** → new project. Offer to generate `docs/DOC_STANDARD.md` from `templates/DOC_STANDARD.default.md` (the 5 built-in types below, as an editable starting point). If declined, fall back to the 5 built-in types for this session only — write nothing to disk beyond the requested doc.

**Extending the standard:** there's no subcommand for adding a type — `DOC_STANDARD.md` is plain markdown. Add a row to its Document Types table and the skill picks it up next time it's read. If Kurt asks for a type that isn't in the table, ask whether to map it to the closest existing type or add a new row (with his confirmation) before proceeding.

**Types with no dedicated template** (custom rows in a project's standard) get this generic shape:
- Title
- Context — why this doc exists, what prompted it
- Content — the substance, structured however fits
- What's Next — forward-looking actions or open questions

## Evidence-First Discipline

This is the core principle. Borrowed from Guide-Frame's Absolute Truthfulness rule.

**The sequence for every claim:**
1. **Find** the code, config, or output that supports it
2. **Cite** it with `file:line` or `file:line-line` format
3. **Write** the documentation grounded in that evidence

**Never:** Think → Write → Hope there's evidence.

**Confidence markers** (use when appropriate):
- No marker = verified, seen in code
- `⚠️ UNVERIFIED` = reasonable inference but not confirmed in code
- `⚠️ STALE` = doc says X but code now shows Y

**When you can't find evidence:** Write `NOT FOUND` and move on. An honest gap is better than a fabricated claim.

## Frontmatter Standard

**Default only** — used when the project has no `DOC_STANDARD.md` of its own (see Doc Standard above). Every doc starts with this YAML frontmatter:

```yaml
---
title: [Descriptive Title]
type: session | feature | architecture | decision | ideation
date: YYYY-MM-DD
author: Kurt Miller + Claude ([Model])
status: active | draft | archived | superseded
confidence: verified | partial | draft
tags: [topic, domain, project]
related:
  - docs/features/related-feature.md
  - docs/decisions/related-decision.md
---
```

## Mermaid Diagrams

Every doc includes at least one Mermaid diagram. The type depends on the mode:

| Mode | Diagram Type | What It Shows |
|------|-------------|---------------|
| session | flowchart | What changed — files, systems, data flow of the session's work |
| feature | flowchart or sequence | System architecture, data flow, component relationships |
| architecture | flowchart + sequence | Full system diagram and request/data flows |
| decision | flowchart | Decision tree — options evaluated, paths taken/rejected |
| ideation | flowchart or mindmap | Concept map, exploration space |

Every diagram includes a comment with generation date and source files:

```
%% Generated YYYY-MM-DD from: [source files or context]
```

Use standard Mermaid syntax (`graph TD`, `sequenceDiagram`, `erDiagram`, `stateDiagram-v2`). Do NOT use C4Context or other extensions that require plugins.

**Escaping rules:** Node labels containing special characters (arrows `→`, slashes `/`, dots `.`, colons `:`, parentheses, dashes `—`) must be wrapped in double quotes: `A["Label with special/chars"]`. Plain alphanumeric labels don't need quotes.

---

## Mode: Session Log

**Purpose:** Capture what happened in a work session. Thin by design — points to feature docs for comprehensive reference.

**When:** End of any work session, or when Kurt says "log this session."

**File:** `docs/sessions/YYYYMMDD-slug.md`

**Steps:**
1. Run `git log --oneline -20` and `git diff HEAD~<n> HEAD` to see commits
2. Run `ls docs/sessions/` to check for existing session logs today (avoid duplicates)
3. Run `date +%Y-%m-%d` and `git config user.name` for metadata

**Template:**

```markdown
---
title: "[Project] — [What Happened]"
type: session
date: YYYY-MM-DD
author: [from git config] + Claude ([Model])
status: active
confidence: verified
tags: []
related: []
---

## What This Session Accomplished

[2-3 sentence summary. Be specific — not "worked on Knox" but "added face admin tab with 6 new endpoints and upgraded vision model to Gemini 2.5 Flash."]

## Diagram

[Mermaid flowchart showing what changed — systems touched, data flow, new connections]

## Features Touched

- [Feature Name](../features/feature-name.md) — [what changed, 1 sentence]
- [Feature Name](../features/feature-name.md) — created (new feature doc)

[If no feature doc exists for something significant built this session, create one.]

## Commits

| Hash | Message |
|------|---------|
| abc1234 | feat: add face admin tab |

## Key Decisions

[Only decisions that aren't captured in a feature doc or ADR. If a decision is significant enough, create a `/docs decision` instead and link to it.]

## Key Learnings

[Optional — omit entirely if nothing generalizable came out of this session. Only include a pattern, gotcha, or validated/invalidated assumption that would apply beyond this specific work.]

- **[Pattern]**: [One sentence, generalizable] — *Confidence: X/10*

## What's Next

- [ ] [Concrete next step]
- [ ] [Concrete next step]

## Blockers

[If none, omit this section entirely.]
```

**Rules:**
- Session logs are **thin** — 50-100 lines max. The feature docs carry the comprehensive detail.
- Every significant feature touched should have a feature doc. If it doesn't exist, create one.
- Don't duplicate content that belongs in a feature doc.
- If a Key Learning is captured, offer to save it as a memory — Claude Code's built-in auto-memory is always available regardless of project. If the project also has its own `memory/learnings.md` convention, offer to append there too in its existing format. Never save automatically or for every session; only offer when something actually generalizes, and only after confirming with Kurt.

---

## Mode: Feature Doc

**Purpose:** Living reference for a feature or system. Always reflects current state. Updated across sessions.

**When:** A feature or system is significant enough to need ongoing documentation. Kurt says "document this feature" or a session log identifies a feature that needs a doc.

**File:** `docs/features/YYYYMMDD-name.md` (date prefix is creation date, kebab-case slug)

**Create vs Update Logic:**
1. Search `docs/features/` for any file whose name ends with `-name.md` (ignoring the date prefix). Use glob: `docs/features/*-name.md`
2. If **not found** → create new file as `docs/features/YYYYMMDD-name.md` using today's date
3. If **found** → read the existing doc (regardless of its date prefix — the date stays as the creation date), identify which sections need updating based on the current session's work, update those sections in place, append a changelog entry, update the `date:` field in frontmatter to today

**Template (new feature doc):**

```markdown
---
title: "[Feature Name]"
type: feature
date: YYYY-MM-DD
author: [author] + Claude ([Model])
status: active
confidence: verified
tags: []
related: []
---

## What This Is

[1-3 sentences. What it does, who it's for, why it exists.]

## Architecture

[Mermaid diagram showing components, data flow, external dependencies]

## Key Components

### [Component Name]
- **Location:** `path/to/file.ext`
- **Purpose:** [What it does]
- **Key details:** [Non-obvious implementation notes]

[Repeat for each significant component]

## API / Endpoints

[If applicable. Table format:]

| Method | Path | Purpose | Auth |
|--------|------|---------|------|
| POST | /api/feature/action | [What it does] | [Required?] |

## Configuration

[Environment variables, feature flags, config files. Table format:]

| Variable | Purpose | Default | Required |
|----------|---------|---------|----------|
| FEATURE_X_ENABLED | [What it controls] | false | No |

## How to Use

[Step-by-step for the most common operations. Include actual commands.]

## Troubleshooting

[Symptom-based. What the user/operator sees → what to do. Borrow Guide-Frame's failure-first approach:]

| Symptom | Likely Cause | Fix |
|---------|-------------|-----|
| [What you see] | [Why] | [What to do] |

## Known Issues

[Current limitations, bugs, technical debt. Be honest.]

## Changelog

### YYYY-MM-DD
- Initial feature doc
- [Key facts about current state]
```

**Update rules:**
- Update the **body** to reflect current truth. Don't leave stale information.
- Add a **changelog entry** at the bottom with date, what changed, and why.
- Update the **date** in frontmatter to today.
- If a section no longer applies, remove it (don't comment it out).
- If the architecture diagram changed, update it.

---

## Mode: Architecture Doc

**Purpose:** System-level documentation for a project or major subsystem. Follows Arc42 structure where applicable.

**When:** Kurt says "document the architecture" or a project needs a system-level overview.

**File:** `docs/architecture/YYYYMMDD-name.md` (date prefix is creation date, kebab-case slug)

**Create vs Update:** Same logic as feature docs — search by slug ignoring date prefix, create with today's date if new, update in place if existing.

**Template:**

```markdown
---
title: "[System] Architecture"
type: architecture
date: YYYY-MM-DD
author: [author] + Claude ([Model])
status: active
confidence: verified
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

---

## Mode: Decision Record (ADR)

**Purpose:** Capture an architectural or significant decision with context, options evaluated, and rationale. Immutable — never updated, only superseded.

**When:** A significant decision is made. Kurt says "record this decision" or a discussion involved choosing between approaches.

**File:** `docs/decisions/YYYYMMDD-topic.md`

**Template:**

```markdown
---
title: "ADR: [Decision Title]"
type: decision
date: YYYY-MM-DD
author: [author] + Claude ([Model])
status: accepted | superseded | deprecated
confidence: verified
tags: []
related: []
superseded_by: null
---

## Context

[What situation or problem prompted this decision. Include constraints.]

## Decision

[What was decided. One clear statement.]

## Options Evaluated

```mermaid
flowchart TD
    Q[Decision: Topic] --> A[Option A]
    Q --> B[Option B]
    Q --> C[Option C]
    A -->|Chosen| R[Rationale]
    B -->|Rejected| RB[Why rejected]
    C -->|Rejected| RC[Why rejected]
```

### Option A: [Name] ✅ Chosen
- **Pros:** [List]
- **Cons:** [List]
- **Why chosen:** [The actual reason]

### Option B: [Name] ❌ Rejected
- **Pros:** [List]
- **Cons:** [List]
- **Why rejected:** [The actual reason]

[Repeat for each option evaluated]

## Consequences

- [What this decision enables]
- [What this decision constrains]
- [What technical debt this creates, if any]

## Revisit When

[Conditions that would make us reconsider this decision.]
```

**Rules:**
- ADRs are **immutable**. Once written, the body doesn't change.
- If a decision is reversed, create a new ADR with `superseded_by` pointing to the new one, and update the old ADR's status to `superseded`.

---

## Mode: Ideation Doc

**Purpose:** Capture an exploration, brainstorm, or early-stage idea. Snapshot in time — never updated.

**When:** A session was about exploring possibilities, not building. Kurt says "capture this idea" or "document this exploration."

**File:** `docs/ideation/YYYYMMDD-topic.md`

**Template:**

```markdown
---
title: "[Topic] — Exploration"
type: ideation
date: YYYY-MM-DD
author: [author] + Claude ([Model])
status: active | parked | pursued
confidence: draft
tags: []
related: []
---

## The Question

[What we were exploring. Frame as a question or opportunity.]

## Concept Map

[Mermaid diagram — ideas, connections, possibilities]

## Ideas Explored

### [Idea 1]
[Description, potential, concerns]

### [Idea 2]
[Description, potential, concerns]

## Key Insights

[What we learned from the exploration, even if we didn't build anything]

## Next Steps (if pursuing)

- [ ] [What would we do first?]
- [ ] [What would we need to validate?]

## Why We Might Not Pursue This

[Honest assessment of why this might not be worth building]
```

---

## Workflow Summary

```mermaid
flowchart TD
    A["/docs invoked"] --> B{Mode specified?}
    B -->|Yes| C[Run specified mode]
    B -->|No| D[Auto-detect from git + conversation]
    D --> E{Commits with new files?}
    E -->|Yes| F[Suggest: feature doc + session log]
    E -->|Modifications only| G[Suggest: session log]
    D --> H{No commits?}
    H -->|Discussion only| I[Suggest: ideation or decision]
    F --> J[Confirm with Kurt]
    G --> J
    I --> J
    J --> C
    C --> K{Feature or Architecture mode?}
    K -->|Yes| L{Doc already exists?}
    L -->|Yes| M[Update body + append changelog]
    L -->|No| N[Create from template]
    K -->|No| O[Create new doc]
    M --> P[Git add + commit]
    N --> P
    O --> P
```

## After Writing Any Doc

1. `git add docs/[path]`
2. `git commit -m "docs: [brief description]"`
3. If a feature doc was created or updated, mention it in the session log
4. If a decision was recorded, link to it from related feature/architecture docs

## Quality Checklist

Before finishing any doc:
- [ ] Checked for a project `DOC_STANDARD.md` and followed it (or used defaults if none exists)
- [ ] Frontmatter is complete (all fields filled)
- [ ] At least one Mermaid diagram included
- [ ] File citations for technical claims (`file:line`)
- [ ] No unverified claims without `⚠️ UNVERIFIED` marker
- [ ] Changelog entry added (for feature/architecture updates)
- [ ] Related docs linked in frontmatter
- [ ] Git committed
