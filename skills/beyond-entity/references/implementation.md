# Code, analysis and implementation status

[Server I/O verification](server-io.md) — Pin the assigned design before generation and require a coverage and evidence report before marking server work complete.

Follow [Security design completion](security.md) for both design and extraction. Review exposure, criticality, PII type/level, encryption, sensitivity and all CIA fields, including nested processor IO. Check security_input_warning and security_review even if schema.yaml is current. Report unresolved fields separately.


## Before editing code

Follow [Ontology](ontology.md) during design, source extraction and implementation. Inspect semantic_sync on design write results. Run beyond_check_semantic_schema with project_id after design or source extraction and before code generation. Review missing expressions, identities, unbound concepts, unconfirmed evidence and unresolved mappings. Technical records can legitimately lack expressions. Correct verified meanings via beyond_update_semantic_expressions, preserving IDs. On stale or missing schema.yaml, use beyond_refresh_semantic_schema within authorized write scope, then check again. Never repeat a successful design write to repair a pending refresh. A current hash describes synchronization, not business approval.

Before implementing graph writes, read schema.yaml with beyond_get_semantic_files and the requested environment with beyond_get_data_graph_targets. For authorized configuration, use beyond_set_data_graph_target with an explicit environment, storage_type, graph_model, namespace, endpoint_env, optional credential_env, sync_mode and enabled. Use registered graph_models. Use environment variable names only. Changing a target does not provision a database or load data.

Generate graph updates in the application or worker for the enabled target. Verify every mapping against BE and current source. Resolve connection settings at runtime, use all identity components and approved predicates with correct direction, and honor the specified outbox, events, CDC or batch strategy. Test idempotent retries, changes, deletes and reconciliation. Respect tenant boundaries and field-level access. Skip unsupported or unconfirmed mappings and report gaps. If the environment, identity, target or policy is ambiguous, continue independent work and resolve the ambiguity before generating dependent writes.

Load current accessible entity/processor schemas through `beyond_load_schema`, including transformations, and keep them in working context. Identify affected processors by model, physical/logical names and verified source mappings. Use `beyond_get_processor(include_transformations=true)` and inspect connected inputs, outputs, storage attributes and transformations even for a bug fix or refactoring.

One file can implement several processors and one processor can span files. Preserve established contracts for behavior-preserving changes. When behavior changes, update affected BE objects, mappings and architecture documents within the authorized work, re-checking current BE state first. Do not create artificial architecture edits for a code-only refactoring.

If the processor/mapping cannot be found, report the gap and continue independent work. A connection error does not prove no design exists. Resolve contract ambiguity before dependent edits. Treat existing code/design divergence as evidence to investigate, not automatic permission to endorse either side.

## Code extraction and analysis runs

Read `code_analysis_guide` for code extraction/validation. Use `beyond_start_code_analysis` with a distinct run ID, actual existing targets, analyzer identity, source basis, explicit scope and limits. `source_commit` is from the source repository, not the BE model repository. AI work uses its own AI/HYBRID run.

Save authorized architecture work, then finish the analysis with actual observed results through `beyond_finish_code_analysis`. A run is bounded to 200 nodes; keep summaries within the returned limits and use `report_ref` for detail. Unsupported or unresolved paths are PARTIAL. Zero findings does not mean safe or CHECKED; CHECKED requires applicable rule IDs, completed checks and no unresolved boundary.

Retries must retain identical inputs for the same run ID. Changed payloads or stale revisions require re-reading and a new run, not overwriting newer observations. Run records are latest observations with bounded history, not historical node snapshots. They are excluded from BE Git staging/restore; an architecture diff does not reconstruct past security/analysis coverage.

## Status and verification

Use the live implementation/test enums from [the tool schemas](tools.md); do not invent values such as `done`. Coding, UX implementation and module test statuses are separate fields. Mark only the status justified by actual design/code/testing evidence. An estimated or generated implementation is not automatically IMPLEMENTED or TEST_PASSED.

Advanced processor implementation/UX status updates and new checkpoints return advisory `transformation_check` / `warnings`. Inspect check status, scope, missing processor count, `has_more` and coverage notes. `UNAVAILABLE` is not clean. Saves remain permitted; warning absence does not prove all flows are modeled.

Verify behavior against the current transformation design with checks appropriate to the change. Re-read saved objects, mappings and status, then perform the [checkpoint handoff](checkpoints.md) for authorized changes. Report code verification separately from BE synchronization and list pending work if MCP writes fail.

## Frontend evidence and coverage

For an actual design comparison, start EXTRACTION with source_commit or source_snapshot_hash and precise scope. At finish set result_summary.architecture_comparison to PARTIAL for limited coverage or DIFFERENCES for verified divergence. Reserve MATCHED for completed FULL PROJECT extraction with no unresolved targets, a clean commit or snapshot and explicit comparison. get_code_analysis.project_comparison is the latest project observation, not live source freshness. Recheck after design or source changes. A checkpoint is not a comparison.

Trace verified frontend use past responses and state, through formatters and event guards to screen, reveal, download (CSV/Excel/PDF), clipboard, storage/cache, print, email, external API or access log. Use a separate SQL projection per handling and destination. Screen rendering uses LOOKUP where allowed, exported artifacts use an existing or predeclared OUTPUT. Preserve real source IDs, transformation names and conditions. Supply other_info.frontend_usage with kind (screen|reveal|download|clipboard|storage|print|email|external_api|log), handling (raw|masked|conditional|derived|unknown), repository-relative source_file, line and optional end_line. Keep guard/log failure evidence in description. Never include samples or credentials. Re-read mappings and preview_semantic_schema(view=protection) for input_reasons, final_uses and final_use_unmapped. No use found is not proof of safety.

## Code to Transformation review across projects

1. Scope. Read the current BE project, branch, recent checkpoints, processor contracts, transformations and ontology. Identify the actual source revision and active entry points. Record included and excluded clients, roles, build variants and files. Start a bounded EXTRACTION run for authorized work.

2. Discover in both directions. Follow data from API, events, files, local state and user input through adapters, stores, selectors, formatters and guards. Independently inventory reachable displays, reveal actions, file exports, clipboard, browser or device cache, logs, print, email and integrations. Trace each destination back to its sources. Check shared components, dynamic branches, server rendering and background paths. Exclude demos or dead code only with evidence.

3. Reconcile by behavior and field identity, not spelling. For each flow record source ID, transform, destination, activation condition, role, handling, evidence location and limits. Report matching, code-only, design-only, divergent and unverified paths separately. A missing edge proves neither absence nor safety. Never infer a route, encryption, authorization or logging success from a name, display mask or attempted call.

4. Model each confirmed destination and handling separately. Reuse existing IDs. Read processor_design_guide:<type> and respect use_lookup. Keep render context in LOOKUP when supported. Declare real exported values as OUTPUT. If a port or guard cannot be represented, preserve evidence and mark the gap PARTIAL. Never invent ports, calls or business predicates. Re-read before and after writes and verify each source/target ID and port. Never retry successful items.

5. Review protection independently for each path. Distinguish missing mapping, generated value candidate, aggregate, unbound parameter and upstream causes. For missing final use, trace consumers or document verified non-use. For unknown boundaries identify both owners and obtain actual audience and exposure restrictions before changing levels. Check raw versus masked export, reveal authorization, audit failure paths and encryption separately. Keep credentials and data samples out of evidence.

6. Verify and hand off. Check semantic synchronization and re-run the protection preview. Compare before/after counts, unresolved causes and independent destination inventory against saved IDs. Provide a concrete next action and evidence for every outstanding issue. Finish the analysis with the actual scope, source revision, unresolved reasons and comparison status. Read back the result. A checkpoint or zero warnings cannot certify synchronization. Re-run on code, architecture or access changes.

## Residual risk review

Before and after changing a design, code, access or output, read the live security_findings_guide. Paginate beyond_list_security_findings across statuses. Match source_file, owner, transformation IDs and attribute IDs through final uses. Inspect risk_state, review_state and review_reasons separately. Include accepted risks in the handoff with display_key, exposure, scope, safeguards, reviewer and expiry. Treat missing evidence or REVIEW_REQUIRED as an outstanding check. Recheck each sink, authorization and audit behavior. Record changed source fingerprints and scope, rescan and verify the saved status. Mask evidence. Never grant, renew or suppress acceptance on your own.

## Confirmed design baseline

MCP 3.2.124+: use beyond_get_design_revision(project_id, branch) before work requiring confirmed design. Checkpoint time, a Git commit and a diagram digest are not confirmation. Pin only a current design_revision. At handoff compare expected_revision (original assignment) and submitted_revision (actual result); repeat before verification and release. Never replace a stale pin automatically. Stop on missing evidence, unavailable tool, changed, revoked, unconfirmed, superseded or conflict. Require current and matches_assignment=true for comparison. Local desktop evidence cannot substitute for server confirmation. This grants no execution authority.
