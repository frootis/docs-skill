# Mode: Feature Doc

**Purpose:** Living reference for a feature or system. Always reflects current state. Updated across sessions.

**When:** A feature or system is significant enough to need ongoing documentation. Asked to "document this feature," or a session log identifies a feature that needs a doc.

**File:** `docs/features/YYYYMMDD-name.md` (date prefix is creation date, kebab-case slug)

**Create vs Update Logic:**
1. Search `docs/features/` for any file whose name ends with `-name.md` (ignoring the date prefix). Use glob: `docs/features/*-name.md`
2. If **not found** → create new file as `docs/features/YYYYMMDD-name.md` using today's date
3. If **found** → read the existing doc (regardless of its date prefix — the date stays as the creation date), identify which sections need updating based on the current session's work, update those sections in place, append a changelog entry, update the `date:` field in frontmatter to today
4. If the glob matches **more than one file** (e.g. a rename left a stale duplicate), stop and ask which one is canonical before writing — don't guess and don't create a third.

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
