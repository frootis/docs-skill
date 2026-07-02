# Mermaid Diagram Conventions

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
