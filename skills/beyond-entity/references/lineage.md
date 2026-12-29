# Lineage and impact analysis

On MCP 3.2.135+ a single physical projection edge can carry multiple transformation_evidence[].operand_roles. Compare the 1-based positions and aliases with projections[].source_operands from the Processor. Check join_recovered against the expression and both JOIN bindings. Roles can be omitted on restricted reads or truncated. Never treat missing roles as proof of absence. See [ordered calculation lineage](transformations.md).

Use `beyond_get_lineage` for bounded traversal; initial requests need verified `entity_id` or `attribute_ids`. Choose direction, depth, canvas scope and policy from the task. Up to 64 explicit roots can narrow wide objects. `beyond_get_entity` / `beyond_get_processor` may embed partial lineage, but detail reads default to no lineage.

## Scope and completeness

Defaults are `lineage_view="context"` and `lineage_policy="focused"`. Focused paths are intentionally selective; use `impact` when the request needs broader supported attribute paths. Both policies exclude SEMANTIC/RELATION paths, so neither implies an unrestricted call graph. Depth, fan-out, scanned-edge and response-byte limits are independent.

Inspect `complete`, `exhaustive`, `policy_limited`, `stop_reasons`, `lineage_status`, continuation and interpretation metadata. An empty or focused/partial result cannot establish absence of dependencies. State the query scope and unresolved boundaries with findings.

## Two different paging mechanisms

1. **JSON transport paging**: assemble `page_content` fragments with `beyond_get_result_page` to recover one complete tool response. See [schema contracts](schema-contracts.md).
2. **Graph traversal continuation**: after assembling that response, follow the opaque `next_cursor` with `beyond_get_lineage` to obtain more graph deltas. Assemble each delta's transport pages too.

Each graph page contains its own edges, not the whole graph. Process each `page_index` once; merge repeated remote-summary IDs as additive fragments, not duplicates to discard. `complete` / `exhaustive` describe the individual response; `traversal_complete` concerns accumulated traversal. The last page alone is not the accumulated result.

Context view contains direct detail and grouped remote summaries. Physical preserves detailed references; logical collapses connected processor-port paths. Read the response interpretation instead of assuming all views share the same shape.

Baseline cursors expire after ten minutes, are process-local and become invalid after project changes or permission changes. Continue on the same worker. Do not merge pages from different revisions; restart the original read when invalidated. Budget changes are permitted but scope, policy and depth are frozen. Never repeat writes to recover graph pages.

Exact parameters: [beyond_get_lineage](tools/beyond_get_lineage.json). Distinguish missing access, parser gaps and absent modeled mappings in the final assessment.

### Source-backed input lineage (MCP 3.2.106+)

Read the live definition of `beyond_update_semantic_expressions`. Inspect the current transformation, full INPUT path, caller and consumer, working branch, current exposure and source revision. Use a separate origin-only batch on the existing project and transformation IDs. Keep semantic expressions and parser output unchanged. Supply the following fields under `updates`.

- Each entry has `kind=transformation`, `id` and `input_origins`. Each origin has `part` (projections or assignments), `target_attribute_id`, `kind`, `source_revision` (full lowercase Git revision), `expression_sha256` (exact UTF-8 raw_expression) and `evidence` containing 2–8 distinct repository-relative `path`, one-based `line` and whole-file `sha256` objects. To supersede an existing proof, supply its previous_sha256 (SHA-256 over sorted compact UTF-8 JSON of input_origin_v1). Never send source text, raw SQL, samples or secrets.
- generated covers a supported input-free generator candidate. Inspect both the call and implementation for hidden data inputs. A name alone is insufficient. Do not certify a derived ID, aggregate or expression with business inputs.
- parameter needs `source_attribute_id` for the exact INPUT leaf of the same processor. Follow its owner, nested path, call-site arguments and actual binding. Preserve all incoming edges and restrictions. Never guess by a duplicate basename.
- entry documents a single INPUT-to-INPUT request assignment from a UI to a different processor. Supply its UI input `source_attribute_id`, user input control, request construction and prefill/selection evidence. Verify there are no other writers. Check displays, reveals and exports separately. This records the input boundary only.
- Re-read each changed item, check semantic sync, risk paths and protection view. Inspect input_origins, input_reasons and other writers separately. A stale binding, unresolved contributor or missing authorization must block the affected plan. When making a security proposal, include all reachable origin anchors unchanged in sources at the same revision. Verify them locally before human review. Refresh and sign the Gateway release after review. Do not grant access, mark project-wide alignment or close findings on the strength of origin evidence.

## INSERT parameter lineage (MCP 3.2.136+)

Use beyond_get_lineage with lineage_view=physical, first upstream from the calculated OUTPUT, then downstream from each INPUT and the OUTPUT. Match source_operands positions (repetitions included) and expression_sha256 to the approved SQL. A ~bind: reference is derived, not a stored relation ID. binding_origin=parameter_recovered and path_status=unverified require a fresh check of source, scope, bindings and policy. Report any missing, truncated or unverified path. Never infer approval from expression metadata or a downstream write.

## Reviewing existing design evidence

MCP 3.2.137+ | Use beyond_preview_design_review(project_id, branch, items) on a working branch with full project access. Use kind=lineage, id=INSERT transformation ID and output_id=OUTPUT attribute ID. Compare every operand occurrence, original SQL, destination and current classifications against independent evidence. With explicit reviewer authorization only, use beyond_apply_design_review with the same identity, preview review_hash, decision=confirm or revoke and a non-secret evidence reference. Never send credentials or personal values. Malformed, ambiguous, unauthorized or stale requests must stop. One item per transformation per batch. Never recreate or edit ~bind IDs. Re-read both physical directions and protection. Review validity is recomputed from current evidence. Treat stale, revoked or unresolved inputs as unverified. Distinguish response_complete, traversal_complete and path_status. Design confirmation does not grant runtime, AI or disclosure rights.
