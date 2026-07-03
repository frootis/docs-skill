# Doc Standard — Detection and Bootstrap

Every project has an implicit or explicit **doc standard** — the document types, their directories, and required frontmatter. Before writing anything, find it. Re-read it fresh on every invocation; it's a living file, not something to cache or memorize.

1. Look for a standard file, in order: `docs/DOC_STANDARD.md`, `protocol/DOC_STANDARD.md`, `.docs-standard.md`.
2. **Found one** → read its "Document Types," "Required Frontmatter," and "Naming Convention" sections (names may vary slightly — read for intent, not exact headers). Use those type names, directories, frontmatter fields, and file-naming rules *instead of* this skill's defaults (see [frontmatter.md](frontmatter.md)) — including any exceptions the project defines (e.g. a project that skips the date prefix for undated/living types). The defaults only apply when no project standard exists.
3. **No standard file, but `docs/` already has subdirectories** (e.g. `guides/`, `runbooks/`, `postmortems/`) → infer the mapping for this one doc from what's already there. Don't silently turn that inference into a permanent policy — ask whether to formalize it into a `DOC_STANDARD.md` (see #4). Note: directories organized by *audience* (e.g. a project with `creator/`, `developer/`, `admin/` reading levels for the same content) are a different axis than doc *type* — don't force those into a type table. Ask how the project actually organizes docs rather than guessing.
4. **No standard file, no `docs/` directory at all** → new project. Offer to generate `docs/DOC_STANDARD.md` from `templates/DOC_STANDARD.default.md` (the 5 built-in types, as an editable starting point). If declined, fall back to the 5 built-in types for this session only — write nothing to disk beyond the requested doc.

## Precedence

- The project standard wins on **every axis it defines**: type names, directories, frontmatter fields, naming convention, and mutability (whether a type is updated in place or always created new). If its Mutability column says a type is a living doc, that overrides SKILL.md's create/update column for the corresponding built-in mode.
- Fallback is **per-section**, not all-or-nothing: a standard that defines Document Types but no Naming Convention gets the default naming (`YYYYMMDD-slug.md`); one with no frontmatter section gets the default schema from [frontmatter.md](frontmatter.md). Use the defaults only for what the standard doesn't cover.
- Custom types invoke like built-ins: `/docs <type> [slug]` works for any type in the project's table. If a requested built-in mode has no counterpart in the project's standard, ask whether to add a row for it before writing.

## Extending the Standard

There's no subcommand for adding a type — `DOC_STANDARD.md` is plain markdown. Add a row to its Document Types table and the skill picks it up next time it's read. If asked for a type that isn't in the table, ask whether to map it to the closest existing type or add a new row (with confirmation) before proceeding.

## Types With No Dedicated Template

Template matching is by **exact type name**: a type named `feature` uses [../templates/feature.md](../templates/feature.md), and so on for the 5 built-in modes. Any other name gets the generic fallback shape below — don't silently substitute a built-in template because a custom type seems similar. Exception: if the standard's Document Types table has a Template column naming a built-in mode, use that mode's template structure with the custom type's name, directory, and frontmatter.

The generic fallback shape:

- Title
- Context — why this doc exists, what prompted it
- Content — the substance, structured however fits
- What's Next — forward-looking actions or open questions
