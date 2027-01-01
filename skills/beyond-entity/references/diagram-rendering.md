# BE canvases and generated diagrams

## Existing BE canvas · MCP 3.2.148+

For a request to **open an existing canvas**, use the read-only path below before the generated-flow workflow.

1. Discover `beyond_list_canvases` and `beyond_render_canvas` on the active runtime and remote host. Check project and branch. Page using coverage.next_offset and resolve a visible canvas by name and ID. Disambiguate duplicate names. Do not inspect the project file directly.
2. Check permission to disclose design metadata to the AI and chat recipients. Viewing a Studio canvas does not grant AI or download rights. If approval is unknown, keep the design in the authorized human viewer. Never relay bearer tokens or owner links.
3. Use `beyond_render_canvas(canvas_id=…,sheet="logical",format="png")` for chat. Use `sheet="physical"` for the physical sheet. Optional `focus_id` frames a visible entity or processor and direct neighbors. HTML provides a read-only pan, zoom and search viewer. Use SVG for authorized vector output. Request JSON only for explicit structured analysis and handle paged responses.
4. The source is the working sheet. A render is neither design approval nor verified implementation. Missing routes are calculated and theme defaults may differ. Empty canvas, missing deployment and denied access are distinct. Never create a snapshot, relayout boxes or substitute a generated diagram to satisfy an open request. For delegated viewing call canvases/list, detail and render with the selected branch and revision. Refresh detail after HTTP 409. Stop on 403.

## Generated diagrams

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

## Confirmed diagrams (MCP 3.2.125+)

1. For a deliverable tied to a confirmed design, discover `revision_binding` and
   `expected_binding` in the live tools. Read `beyond_get_design_revision` for
   the assigned project and BE branch. Stop on a missing confirmation, drift,
   different assignment or revoked access. A caller review and a checkpoint
   cannot substitute for BE confirmation.
2. Supply `revision_binding` on each fresh render. Use `project_id`, BE `branch`,
   `view_type` (architecture or sequence), full `design_revision` and `mode`.
   For `code`, include the authorized `repository_id`, `git_branch` and full
   committed `source_revision`. Inspect that commit. Cite repository-relative
   `path:line` or `path:start-end` in `source_refs` for every selected
   Transformation (architecture) or call/return/self step (sequence).
   No absolute paths, credentials, uncommitted evidence or changes to host
   mappings. Use `design_only` solely for an explicitly design-only scope,
   without code claims. Never downgrade a failed code check to this mode.
3. Reopen each `view_id` with `beyond_get_architecture_view` and the independently
   assigned values as `expected_binding`. When checking delivery, compute
   `expected_html_sha256` from the received bytes and require
   `verification.delivery_status=matched`. Require `verification.matches_assignment=true`.
   Report the BE and Git revisions, view ID, graph `content_revision`,
   `html_sha256`, check time and gaps separately. A missing view does not invalidate
   its sibling. Neither a preview, a refresh nor a historical view proves a match.
   A matching revision and valid line ranges do not prove behavior, approval to
   execute, test success, merge or deployment.

### Delegated diagram review (3.2.127+)

For a Studio handoff call `beyond_get_architecture_view` as the owner with
`sharing_only=true`, the assigned `expected_binding` and the received HTML
digest if available. Never forward owner URLs, paths, HTML or local copies.
`local_only` requires a separately authorized transfer. For `unverified`
recheck the assignment and render a fresh bound view when necessary.
A server pin identifies one snapshot for a human operator to review. It
grants no access. Do not issue or widen a grant. The BE server must validate
the delegated session and the explicit diagram permission for every list,
detail, HTML preview and AI use. Only the dedicated AI projection may feed
a model, subject to the current disclosure policy. Drop previous results on
revocation, expiry or mismatch. Never fall back to an owner session.
