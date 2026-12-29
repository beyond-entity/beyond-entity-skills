# Transformations and SQL data-flow notation

Follow [Security design completion](security.md) for both design and extraction. Review exposure, criticality, PII type/level, encryption, sensitivity and all CIA fields, including nested processor IO. Check security_input_warning and security_review even if schema.yaml is current. Report unresolved fields separately.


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

### Source-backed input lineage (MCP 3.2.106+)

Read the live definition of `beyond_update_semantic_expressions`. Inspect the current transformation, full INPUT path, caller and consumer, working branch, current exposure and source revision. Use a separate origin-only batch on the existing project and transformation IDs. Keep semantic expressions and parser output unchanged. Supply the following fields under `updates`.

- Each entry has `kind=transformation`, `id` and `input_origins`. Each origin has `part` (projections or assignments), `target_attribute_id`, `kind`, `source_revision` (full lowercase Git revision), `expression_sha256` (exact UTF-8 raw_expression) and `evidence` containing 2–8 distinct repository-relative `path`, one-based `line` and whole-file `sha256` objects. To supersede an existing proof, supply its previous_sha256 (SHA-256 over sorted compact UTF-8 JSON of input_origin_v1). Never send source text, raw SQL, samples or secrets.
- generated covers a supported input-free generator candidate. Inspect both the call and implementation for hidden data inputs. A name alone is insufficient. Do not certify a derived ID, aggregate or expression with business inputs.
- parameter needs `source_attribute_id` for the exact INPUT leaf of the same processor. Follow its owner, nested path, call-site arguments and actual binding. Preserve all incoming edges and restrictions. Never guess by a duplicate basename.
- entry documents a single INPUT-to-INPUT request assignment from a UI to a different processor. Supply its UI input `source_attribute_id`, user input control, request construction and prefill/selection evidence. Verify there are no other writers. Check displays, reveals and exports separately. This records the input boundary only.
- Re-read each changed item, check semantic sync, risk paths and protection view. Inspect input_origins, input_reasons and other writers separately. A stale binding, unresolved contributor or missing authorization must block the affected plan. When making a security proposal, include all reachable origin anchors unchanged in sources at the same revision. Verify them locally before human review. Refresh and sign the Gateway release after review. Do not grant access, mark project-wide alignment or close findings on the strength of origin evidence.

## Lifecycle checks (MCP 3.2.111+)

Use be.function.execution/v1 for existing contracts. For decisions sharing a source state, internal steps, bounded work groups or scoped deletes, require be.function.execution/v3 in execution_review.supported_formats and the registered contract. Pin function.expected_revision and review execution_requirements against independent confirmed PROCESS, ROLE, STATE and RULE result IDs. Compare every (from, decision, to, guard) after server locking. Never drop a branch or downgrade. Use only public entrypoints. Keep internal_steps non-callable. Review all related parts together under the registered work_group and require server-side cumulative enforcement across requests. Match delete_guards to permitted routes, the exact target and server-bound filters. Check transaction_contracts revision, branch locks, precommit checks, rollback, validation before key claim, replay authorization and atomic receipts. For independent batch outcomes use per_item, each_item and ordered_replay with atomic progress. For versioned group publication require MCP 3.2.118+, execution_review.supports_atomic_revision and an explicit all_or_nothing contract. Verify batch_mode=all_or_nothing and stop on atomic_revision gaps. Never split an atomic request into individual calls. For one queued effect after two independent decisions require MCP 3.2.123+, execution_review.supports_joint_effect and identical joint_effect declarations across both functions' requirements, execution and transaction contracts. Pin distinct roles, guards and commands. Lock the same stable row exclusively, recheck the same basis revision and queue only with the last receipt. Preserve separate original responses, reauthorize before replay, and require the signed 15-case joint suite including both orders and concurrent sessions. Never infer delivery from queue insertion. For reapproval after a basis change require MCP 3.2.122+, execution_review.supports_reapproval and matching reference_recheck.reapproval under execution_requirements, execution_contracts and transaction_contracts. Pin a distinct confirmation function, its transaction revision and reverse guard. Preserve history and declared effects. For provider comparison require MCP 3.2.130+, execution_review.supports_function_outcomes and a matched execution.outcome under function_review. Use independent implementation evidence. Follow the outcome comparison in the ontology reference. Legacy absence never proves equivalence. On MCP 3.2.129+ pin the same non-empty unique preserved_effects ID list under reapproval in all three contracts. Require exact before/after effect_digests per ID. Omission is legacy reserved evidence only. Never invent an effect. Lock and compare the preview, return a new target revision to pending and reauthorize against its confirmed basis. Require a fresh command key. Never inherit approval, replay the original receipt or disclose results after revocation. Require the signed 22-case reapproval suite. For a single target referencing multiple records or requiring automatic marker recovery require MCP 3.2.121+, execution_review.supports_reference_set and reference_recheck.collection on all three pins. Use membership=complete_server_set, baseline=last_confirmed, restore=all_equivalent, notifications=monotonic_per_key, clear=marker_only. Add confirmed_revision, marker_action and affected_keys to audit. Lock the complete server-owned set. Distinguish an explicit undecided value from an unreadable source. Retain one pending item for all changed keys. Never clear on missing evidence, use an intermediate revision as baseline, or reopen from late notifications. Record each key and revision on recovery. No automatic approval. Verify 12 cases and the signed reference_set suite. For existing single-target writes that depend on a versioned reference require MCP 3.2.120+ and execution_review.supports_reference_recheck. Pin matching reference_recheck in execution_requirements, execution_contracts and transaction_contracts. Keep target revision strict. Lock the complete BE reference key, compare original and latest business basis under the pinned rule, run current_checks against the latest revision, and audit both revisions. Changed basis returns NEED_CONFIRM with affected keys, unchanged state and effects and one pending review per subject. Block unknown data or commit races. Require all eight reference checks and live reauthorization. Never send raw snapshots or treat a preview as permission. For a separate parent revision require MCP 3.2.119+, execution_review.supports_parent_revision, revision_scope=parent_and_members and matching parent_revision on all three declarations. Bind complete groups and both expected revisions. Stop on unresolved parent_revision gaps. Never claim runtime enforcement from a design verdict. For legacy state-only writes require be.function.execution/v2 in execution_review.supported_formats and the registered contract. For create use expected_revision=false in preconditions and state {initial, revision: 1, guard}; for existing use expected_revision=true and state {select: server_after_lock, default: deny, cases: [{from, to, guard}]}. Reference confirmed STATE and RULE knowledge IDs implementedBy the same processor. Each guard must cite the exact state revisions. In v2 allow one case per source state. Reauthorize under lock and reject zero or multiple matches. Never substitute none, a fake predecessor or client dispatch. DELETE FROM BE_OBJECT('verified_entity_id') with stored action, meaning and qualification yields a lifecycle=delete rule on the visible target concept. Do not infer a target from filters, fabricate output mappings or assume audit retention or execution.

## Service proposals and transaction evidence

For unregistered service review, use beyond_review_generation with one function_button or new_api part and function_proposal={}. Use only actual BE IDs for the design evidence. Include the function ID, batch size and registered function revision when known. Keep internal processors out of the actual invocation. Inspect the redacted gaps and responsible owners. Preview a proposed service using function_proposal.candidate containing business_function and execution_contract only. Never set policy, business requirements, pins, transaction references or confirmation on behalf of owners. Do not use a schema file replacement to bypass review. An authorized BE reviewer must compare and register the service in BE, then rerun the complete combined plan. Require independent observed effects, exact affected sets, server job and ordinal evidence including inaccessible items, and authoritative source order for delayed events where relevant. Pin design, source, build, release, function and policy revisions. Missing evidence remains unverified. A preview, registration or verifier PASS never authorizes execution.

When the redacted function_review.verification_format is be.transaction.verify/v2, the authorized BE reviewer must use the full BE template for all required cases. Pin the completed test contract before collecting independent observations. Verify apply, rollback and replay with separate run IDs, the original receipt digest, fresh authorization and zero repeated mutations. Missing evidence is UNVERIFIED. Do not infer a passed test from registration, omit required cases, or substitute one v1 report. Use only opaque test IDs. Never send private templates, receipts or row values to AI. Check the independent Gateway suite settings and signed release before deployment.

For first publication and same-state republication (MCP 3.2.117+), use the opt-in be.function.execution/v3 preconditions.kind=versioned with batch=single for a single locked business key. Re-read actual entity PK and revision attribute IDs, INSERT and UPDATE of the current record, distinct append-only history and optional transactional outbox mappings. Require separately confirmed RULEs for absent → published and published → published, no client-selected decision and identical revision_write in the requirement, service declaration and confirmed transaction. Do not invent states, identifiers, rules, approvals or an initial design from a shift INSERT. Keep function.expected_revision separate from the data revision. At execution, reauthorize, recover a matching receipt first, use expected 0 only on absence and require a positive exact match for +1. Never overwrite on conflict. Review state_mode=versioned, revision_write gaps and the six mandatory versioned_state cases in the BE reviewer UI (first, duplicate, next, stale, abort, retry). Verify rollback including history and outbox, retry without duplicate writes, and a signed Gateway test suite. Use an isolated opaque test key. Do not send raw keys or test templates to the agent. This mode does not grant execution rights or batch approval.

For multi-key first publication or same-state republication (3.2.118+), establish the failure boundary with the owner. Preserve successful independent groups as separate commands. Tie explicitly linked changes such as a swap to one registered command. Never infer a group from adjacent edits. Count all submitted keys against max_batch including unchanged members. Verify the server-owned work group, one transaction revision, full PK and expected_input per member. Check live command and member permissions before replay and again under lock. Bind the whole canonical body including membership, values and expected revisions. Require identical batch maps in execution_requirements, execution_contracts and transaction_contracts with mode=all_or_nothing, item_key=business_key, authorize=command_and_each_item, results=whole_receipt, duplicates=reject, lock_order=business_key, changes=changed_only, fingerprint_order=business_key, membership=server_verified. Require limit_scope=server_work_group, matching max_batch > 1, with_effect and committed_only. Use one receipt, no per-item cursor. Verify the seven atomic_revision cases in BE using distinct synthetic key digests in business-key order. Check mixed insert/update, stale member, denied member, duplicate key, late rollback, changed-only writes and reversed-order replay. Pin the exact signed suite in Gateway. A design verdict or report alone grants no execution rights. Never send test keys, templates or receipts to AI.

For an independently versioned parent and fixed-size members, read the actual BE one-to-many relation, all key pairs, both full PKs and revision attributes. Require server-owned complete membership, a distinct parent expected input, separate parent INSERT, UPDATE and history INSERT steps and exclusive parent locks before member locks on every route. Pin batch.revision_scope=parent_and_members and identical parent_revision maps (relation, resource, key, revision_attribute, expected_input, members_per_parent, advance=once_if_any_changed, insert, update, history) in the business requirements, function declaration and confirmed transaction. Count all submitted members including unchanged ones. Keep the function revision, transaction revision, parent and member revisions independent. Only changed members advance. Each affected parent advances once. A no-op advances neither. One command, one receipt, one commit including both histories and any outbox. Never invent a missing parent from a receipt or split a group. Compare function_review.execution.revision_scope and require the signed 12-case suite including parent conflict, denial, incomplete group, late parent failure and no changes. Use opaque isolated digests in parent lock order with member blocks in the same order. Do not grant execution or expose internal evidence.

## Durable design imports (MCP 3.2.134+)

Check tools/list for beyond_design_batch. Desktop batch_mode and beyond_batch_stop
only manage connection reuse. They do not publish or recover semantic changes.
For a reviewed import with full project write and canvas access, use the active
project_id on every call. Keep the branch fixed and avoid concurrent edits.

### Desktop connection reuse and safe shutdown

- Discover live tools and check the checkout input schema before using either feature.
  For repeated local project operations, use
  `beyond_checkout_project({"project_id":"<active-id>","batch_mode":true})`.
  Confirm the selected local project and batch mode. Do not send batch_mode to
  remote checkout. On older MCPs without beyond_design_batch use existing
  multi-object tools and normal per-call verification. Never assume sync was deferred.
- batch_mode defaults to false. It reuses connections for local core calls. The
  desktop edit lock is acquired per call. A quiet connection closes after 30 seconds
  and reopens on demand. This neither commits a whole import nor ends a design batch.
- Await outstanding calls. In a finally block call `beyond_batch_stop({})` on the
  same local session, including on failure. This is safe after idle timeout and
  preserves project selection, batch mode and committed data. Check out again with
  batch_mode=false to disable reuse. Never call finish blindly in finally.
- Example for 110 independent transformations: status → begin → apply 50 → apply 50
  → apply 10 → verify receipts → finish once → inspect sync and security → stop.
  Use one batch_id across chunks. Avoid other writes, concurrent chunks, branch
  switches and unattended pending batches. On interruption, stop sending items,
  reconnect, inspect status and reconcile first. A new begin discards finished
  receipts, so never use a new batch to retry an uncertain submission.

### Design batch lifecycle

1. action=status first. If pending, reconcile that batch before starting another.
   action=begin returns batch_id and replaces the previous finished receipt. Archive
   previous results first. Keep a stable key per operation, not per delivery attempt.
2. action=apply with batch_id and 1–50 items. Example item shape (replace IDs):
   `{"key":"map-01","tool":"beyond_add_transformation_by_sql","arguments":{"processor_id":"...","sql":"...","transformation_name":"..."}}`.
   Use the nested tool's full current schema, security metadata and evidence.
   Submit dependent operations only after reading the saved IDs. Each writer commits
   independently. Drain pages, inspect each item, counts and security warnings.
   The same key and arguments return saved IDs without re-execution. A changed
   payload conflicts. Reconcile failed/partial items and send only verified missing
   work under new keys. Never blindly retry unknown items or restart the import.
3. After a disconnect, checkout the same project and branch as the same user and
   read status. Verify persisted objects, including beyond_get_processor with
   include_transformations=true and both source and target attribute IDs.
   Resume missing items only. Use finish normally or recover after interruption.
   Both reconcile the saved design once, without replaying writes or rolling back
   successful items. Unknown receipts still require manual reconciliation.
4. Until finished, treat batch_pending as unchecked. Inspect finish/recover semantic_sync, security findings and individual
   receipts before handoff. If the response was lost or edits followed, verify
   beyond_check_semantic_schema once. Do not refresh after every item. Finished does not mean
   all items succeeded or that any security policy was approved.

## Ordered calculation lineage (MCP 3.2.135+)

- Give each SQL source role a distinct alias. Bind the same verified BE object twice for a self-join. Preserve the order of noncommutative arguments and explicit JOIN conditions. Declare the real Processor OUTPUT port before storing the SELECT. Never invent a persistence entity for a returned calculation.
- Re-read beyond_get_processor with include_transformations=true. Compare projections[].source_operands in 1-based expression order against raw_expression, JOIN roles, source attribute IDs and target attribute ID. Repeated IDs can be valid. source_attributes is a mapping list, not the argument order. A legacy join_recovered role needs a matching stored JOIN and the same source owner. Empty or absent operands do not establish a complete calculation. Review ambiguous roles and nested queries in the source, without guessing missing edges.
- For a verified output-only calculation with a single business subject, use version: 1 and action with optional meaning, qualification and rationale. Leave direct pass-throughs unset. Do not use an entity claim to represent a processor output. Check beyond_check_semantic_schema and compare derived_rules[].processor_output with the actual output and ordered operands. An annotation is design evidence only. It grants no execution rights and does not establish the computed value. Keep normal PII, encryption and boundary checks.
- On full-project beyond_get_lineage reads, inspect transformation_evidence[].operand_roles on the matching physical projection edge. Preserve one physical dependency even when multiple roles use that ID. Restricted graphs may omit roles. Verify subtraction in both orders, distinct outputs, filters and negative cases with synthetic data.

## INSERT parameter lineage (MCP 3.2.136+)

For calculated INSERT VALUES, declare each named bind as an unambiguous caller INPUT. Verify source_attributes by ID and source_operands by occurrence, including repeated binds. Compare raw_expression and expression_sha256 for operators, parentheses and constants. Check both directions INPUT → OUTPUT → destination with beyond_get_lineage (physical). Check sensitivity, CIA, PII type/level and encryption against inputs and destination. New OUTPUTs inherit design requirements, never runtime or release approval. Conflicting methods/types need explicit review, never a numeric maximum. Legacy parameter_recovered is read-only evidence, path_status=unverified. Recheck current bindings, policy and source revision. Never promote notes or inferred dependencies to verified execution, Instant or AI authorization.

## Reviewing existing design evidence

MCP 3.2.137+ | Use beyond_preview_design_review(project_id, branch, items) on a working branch with full project access. Use kind=lineage, id=INSERT transformation ID and output_id=OUTPUT attribute ID. Compare every operand occurrence, original SQL, destination and current classifications against independent evidence. With explicit reviewer authorization only, use beyond_apply_design_review with the same identity, preview review_hash, decision=confirm or revoke and a non-secret evidence reference. Never send credentials or personal values. Malformed, ambiguous, unauthorized or stale requests must stop. One item per transformation per batch. Never recreate or edit ~bind IDs. Re-read both physical directions and protection. Review validity is recomputed from current evidence. Treat stale, revoked or unresolved inputs as unverified. Distinguish response_complete, traversal_complete and path_status. Design confirmation does not grant runtime, AI or disclosure rights.
