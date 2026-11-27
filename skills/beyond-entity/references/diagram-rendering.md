# Code-verified diagram rendering

Before calling either `beyond_render_architecture` or `beyond_render_sequence`, read
BOTH the relevant source code and latest BE definitions through MCP. Use the live
[diagram_rendering_guide](guides/diagram_rendering_guide.json) and installed tool
schemas. Tool discovery is required: a source-generated catalog does not establish
that a connected server has deployed the tool.

## Select the requested logic

1. Identify the code repository, branch/commit and any dirty-file scope. Trace the
   requested user action from its entry point through calls, guards, storage and
   responses. Read actual implementation, not just documentation or file names.
2. Load current BE schemas and inspect candidate Processor INPUT/OUTPUT,
   Transformations, owning models and referenced Attributes. `beyond_search` and
   `beyond_grep` identify candidates; neither proves relevance to the code path.
3. Filter exact Transformation IDs against that path. Exclude other actions sharing
   the same Processor. Split broad workflows into focused diagrams when needed.
   Keep source references and inclusion/exclusion reasons for the selected scope.
4. Disclose missing fields, stale mappings and code operations without BE mappings.
   Never fabricate BE IDs or connections. Source unavailability leaves filtering
   incomplete: request the relevant source while continuing BE inspection; do not
   render BE-only guesses as a code-verified flow.

## Call the renderer

- Architecture: pass only selected `transformation_ids`; optional `processor_ids`
  and `entity_ids` add context boxes. References are BE dependencies, not proof of
  runtime invocation or execution order. Names and Attributes are read live by MCP.
- Sequence: pass `participants` as BE object IDs in left-to-right order and ordered
  `steps`. Use `call`, `return` or `self` with `from`, `to`, `message`, optional
  `transformation_ids` and `source_refs`. Open `alt`, `opt`, `loop` blocks, use
  `else` inside `alt`, and close each with `end`. Derive order/guards from code,
  never Transformation processing order or BE reference direction.
- A code-verified sequence operation without a BE Transformation may use no
  `transformation_ids`; disclose the missing mapping. The renderer validates BE
  identity/access and ownership but does not verify source code or caller claims.
- Both tools save immutable HTML usable in a browser or BE app WebView. Use
  `beyond_get_architecture_view` to verify saved selection/steps and HTML, then
  deliver its HTML link. A prose explanation alone does not fulfill an HTML request.
  `beyond_list_architecture_views` lists both types. Refresh preserves exact steps
  and selection; it does not re-analyze code. Re-check changed code independently.

## Report and authorization boundaries

Report code basis, selected scope, omissions and meaningful gaps. Compare added/
removed selections only against an actual same-scope baseline. Distinguish scope
reductions, code-driven filtering and BE design changes; never invent diff counts.

A diagram/review request authorizes the requested artifact, not BE design changes,
analysis run/status writes or checkpoints. Existing snapshots and project design
remain untouched. If a tool is absent, report the deployment gap instead of
claiming it was called.
