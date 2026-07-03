# Mode: Decision Record (ADR)

**Purpose:** Capture an architectural or significant decision with context, options evaluated, and rationale. Immutable — never updated, only superseded.

**When:** A significant decision is made. Asked to "record this decision," or a discussion involved choosing between approaches.

**File:** `docs/decisions/YYYYMMDD-topic.md`

**Template:**

```markdown
---
title: "ADR: [Decision Title]"
type: decision
date: YYYY-MM-DD
author: [author] + Claude ([Model])
status: accepted | superseded | deprecated
confidence: verified | partial | draft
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
