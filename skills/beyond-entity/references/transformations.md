# Transformations and SQL data-flow notation

Read current `transformation_design_guide` and, for handler bindings, `controller_sql_input_guide`. Read source/target objects, attributes and existing transformations before editing. Use `beyond_get_processor(include_transformations=true)` / `beyond_get_transformations`.

## Name and rename transformations

For new transformations, supply a short human-readable action and purpose in `transformation_name`, such as "Fetch active orders" or "주문별 결제 합계 계산". Use the project's logical naming language. Keep SQL in the SQL field.

For a name-only change, discover the live [`beyond_rename_transformation` contract](tools/beyond_rename_transformation.json). Read the current processor and its transformations to verify the returned `transformation_id`, owning `processor_id`, current name, SQL and mappings. Call the rename tool with `transformation_id` and the desired non-empty `transformation_name`. It preserves the transformation ID, original SQL, processing order, items and lineage. Deleting and recreating a transformation just to change its name can discard that identity and related metadata.

Inspect `success` and the returned `data.transformation_id`, `processor_id`, `transformation_name`, `previous_name` and `changed`. A successful `changed=false` means the trimmed name already matched. Re-read the transformation to verify the new name and retained mappings. Renaming changes the label only, so use the relevant mapping or ordering operation for behavioral changes. If the connected runtime lacks the rename tool, report the capability gap and pending rename.

## Represent actual flows

BE SQL is data-flow notation; BE records lineage and does not execute the SQL. Review verified flows across UI/state, controller, service, integration and storage layers, including code that never runs SQL. One processor may contain multiple transformations.

Use `beyond_add_transformation_by_sql` with `processor_id` and a supported single SELECT, INSERT, UPDATE or DELETE. A SELECT maps verified source results or caller inputs to the current processor. INSERT into another processor maps arguments directly to its existing INPUT; it does not assert a runtime database write. Preserve verified expressions and conditions.

For a verified business effect, supply semantic_expression as YAML text with
version 1 and action. Optional claims contain predicate, optional role and qualification.
For example, use action: archive and claims: [{predicate: derivedFrom, role: source}]
only when supported by the implementation. A source claim runs from mapped target to source.
Leave simple pass-throughs unset. Inspect every affected flow and keep ambiguous
mappings unresolved. Recheck conditions and guard logic in source code.
See [Ontology](ontology.md) for binding and verification.


Read all `auto_created_attributes` and IDs. Do not add them twice. Automatic targets are flat and follow `use_lookup`; pre-create nested targets when object/array contracts matter. Reuse verified OUTPUT targets for final results. Never create dummy INPUT, OUTPUT, LOOKUP, payload entities or `SELECT 1` just to draw an edge.

## Identify objects and fields precisely

Use verified physical names with aliases and explicit result aliases. Quote punctuation, spaces and literal dots with double quotes/backticks; escape an embedded quote by doubling it. A quoted `"model.onnx"` is one name; unquoted `schema.table` is qualified. Single quotes are strings.

If names collide, qualify with a verified model ID/name/schema, or use `BE_OBJECT('<verified object ID>')`. A bare ID-shaped identifier is still interpreted as a name. Cross-model sources are permitted within current canvas permissions. Never pick an ambiguous candidate without checking it.

Keep external/request values as named binds such as `:customerId`; do not inline real user values. External processor SELECT projections read OUTPUT/NONE, while predicates can bind request INPUT/LOOKUP. For controllers, use exact handler paths and current nested contracts. INSERT destinations must resolve to existing callee INPUT fields; do not fall back to similarly named OUTPUT/LOOKUP. Mixed controller handlers are rejected.

## Parser boundaries and recovery

Use `SQL_SYNTAX`, `SQL_OBJECT_NOT_FOUND`, `SQL_ATTRIBUTE_NOT_FOUND`, `SQL_AMBIGUOUS_OBJECT`, `SQL_AMBIGUOUS_ATTRIBUTE`, `SQL_ACCESS_DENIED` and `SQL_UNSUPPORTED` to choose a correction. Refresh live schemas/fields and correct SQL or verified model gaps. Do not rename objects or invent schema to suppress errors. A failed single conversion must not be treated as saved work.

The baseline supports top-level SELECT UNION / UNION ALL / UNION DISTINCT with positional targets named by the first SELECT. Branch predicates stay separate. INTERSECT/EXCEPT, nested/parenthesized compound queries, aggregate/GROUP BY branches, INSERT with compound SELECT and compound ordering/limits are outside that contract. Read the exact [tool description and schemas](tools/beyond_add_transformation_by_sql.json) before using advanced syntax; the live server may differ.

Parameterless SQL reads may create object-level QUERY_PARAMETER dependencies without attribute IDs. This does not provide a general execution-call graph. For pure control calls, DDL or unsupported propagation, record caller, target, condition and actual source evidence in supported metadata/documents; state the representation gap. In-memory results do not imply a backing store.

Re-read saved transformation IDs, target attributes, conditions and ordering. Existing transformations are not implicitly rewritten/deleted, and stored raw SQL is not rewritten on renames. Before completion, inspect `transformation_check` / warnings and report saved/reused mappings, justified exclusions and unresolved flows. A successful conversion proves only that submitted mapping.

## Frontend evidence and coverage

Trace verified frontend use past responses and state, through formatters and event guards to screen, reveal, download (CSV/Excel/PDF), clipboard, storage/cache, print, email, external API or access log. Use a separate SQL projection per handling and destination. Screen rendering uses LOOKUP where allowed, exported artifacts use an existing or predeclared OUTPUT. Preserve real source IDs, transformation names and conditions. Supply other_info.frontend_usage with kind (screen|reveal|download|clipboard|storage|print|email|external_api|log), handling (raw|masked|conditional|derived|unknown), repository-relative source_file, line and optional end_line. Keep guard/log failure evidence in description. Never include samples or credentials. Re-read mappings and preview_semantic_schema(view=protection) for input_reasons, final_uses and final_use_unmapped. No use found is not proof of safety.

## Residual risk review

Before and after changing a design, code, access or output, read the live security_findings_guide. Paginate beyond_list_security_findings across statuses. Match source_file, owner, transformation IDs and attribute IDs through final uses. Inspect risk_state, review_state and review_reasons separately. Include accepted risks in the handoff with display_key, exposure, scope, safeguards, reviewer and expiry. Treat missing evidence or REVIEW_REQUIRED as an outstanding check. Recheck each sink, authorization and audit behavior. Record changed source fingerprints and scope, rescan and verify the saved status. Mask evidence. Never grant, renew or suppress acceptance on your own.
