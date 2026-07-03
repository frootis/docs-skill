# Mode: Session Log

**Purpose:** Capture what happened in a work session. Thin by design — points to feature docs for comprehensive reference.

**When:** End of any work session, or when asked to "log this session."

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
confidence: verified | partial | draft
tags: []
related: []
---

## What This Session Accomplished

[2-3 sentence summary. Be specific — not "worked on the API" but "added per-key rate limiting with 2 new internal endpoints and fail-open handling for Redis outages."]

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
- If a Key Learning is captured, offer to save it as a memory — Claude Code's built-in auto-memory is always available regardless of project. If the project also has its own `memory/learnings.md` convention, offer to append there too in its existing format. Never save automatically or for every session; only offer when something actually generalizes, and only after confirming with the user.
