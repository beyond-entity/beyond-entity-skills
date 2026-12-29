# Attribute classifications and security findings

[Server I/O verification](server-io.md) — Check payload protection independently of log redaction. Deny unapproved transmission and keep ambiguous evidence unverified.

## Security design completion

Treat security metadata as part of every new design and code-to-design extraction. Read `beyond_get_usage_guide(workflow="attribute_security")` and confirm the live tool schema before writing. Inspect existing model and field declarations before changing them.

1. Establish model exposure (1 isolated, 2 internal, 3 partner, 4 external, 5 public) and criticality. Exposure 0 on a model is unknown. Verify entity criticality and whether each processor inherits the model or uses an explicit override. Check AI inputs, relays, deployment and runtime recipients independently.
2. For every entity field, nested processor INPUT, LOOKUP and OUTPUT, supply evidence-based `pii_data_type`, `pii_level`, `encryption_level`, `sensitivity_level`, `confidentiality`, `integrity` and `availability`. Check generated keys and fields after creation. Use exact PII enum names and the BE legal category mapping. Only use NA with 0 after confirming non-personal data. Sensitivity 0 is unspecified. An inherited level or a masked UI does not prove output protection.
3. Don't let defaults decide. A missing encryption input can become 0, and partial CIA input can fill omitted letters with L. Distinguish genuine NONE from missing evidence. If evidence is missing, retain known values, leave gaps open and identify the missing source or decision owner. Never bulk-fill NA, 0, public or LLL to suppress a warning. Use individual attribute updates for CIA.
4. Inspect `semantic_sync.security_input_warning` for request omissions and `semantic_sync.security_review` for stored gaps. Re-read affected objects. Run `beyond_check_semantic_schema` and report `security_review.status`, affected scope and actions separately from schema freshness. The check returns at most 20 examples. Use `beyond_preview_semantic_schema(view="design")` for full details with authorized access and `view="protection"` for propagation and actual final uses. Check exports separately from display. Recheck after corrections.
5. Treat an absent or unchecked report as unverified. Do not declare a design security-complete while facts are unresolved. A complete set of declarations never grants runtime access. Check Security Boundary Crossing before sending information to AI.


## Attribute metadata

Read live `attribute_security_guide`. `pii_data_type` takes an exact enum name (for example `DRIVER_LICENSE`) independently of `pii_level`. On modification, omission preserves it and null clears it.

`encryption_level` is an integer: 0 NONE, 1 MASKED, 2 ENCRYPTED, 3 HASHED, 4 KEYSERVER. New attributes default to 0; omission on modification preserves; 0 clears; null is rejected. Classification metadata does not encrypt runtime data. Inspect actual implementation before claiming protection.

Use `beyond_find_attributes` with verified filters and top-level `object_types`. A read restricted to some objects/canvases cannot establish project-wide absence. Use classification evidence and the selected guide, not names alone, when assigning values.

## Findings

Read live `security_findings_guide` before writes. Use `beyond_add_security_findings`, `beyond_list_security_findings`, `beyond_modify_security_finding`, `beyond_delete_security_findings` and `beyond_record_security_scan` for their actual contracts. Fingerprints identify findings; findings, target mappings and standard snapshots are saved atomically under the tool's documented scope. Mask secrets in evidence.

Do not submit an automated scanner decision as a human risk acceptance. Automated scan items exclude status, status_reason, accepted_until and branch; branch is supplied at the top level. Default scanner refresh preserves metadata; `refresh_scanner_fields=true` refreshes supplied scanner fields/mappings but preserves human decisions and first-detected history.

## Complete versus partial scans

Only a successful `complete=true` scan can mark absent findings FIXED within its exact explicit rule/file/model scope and branch, and only with required all-canvas access. Never use the last batch of a partial scan as a complete scope. Requests support at most 200 findings: larger scans require exact disjoint scopes, or remain partial.

Reappearing FIXED findings become REOPENED; ACCEPTED_RISK and FALSE_POSITIVE remain unchanged. Restricted access, missing files, failed checks or incomplete analysis do not justify absence reconciliation.

Linked complete scans require an explicitly CHECKED PROJECT root or matching scoped MODEL root. Incremental reconciliation requires exact source-file scope; individual checked nodes do not authorize broader resolution. Use the actual analysis run ID when linking analysis and findings. Read current scan/analysis definitions before setting coverage fields.

Verify saved finding IDs, mappings and scope. Report checked rules/files, unsupported paths, findings and actual resolution decisions separately. No findings does not prove the system is secure.

## Frontend evidence and coverage

Trace verified frontend use past responses and state, through formatters and event guards to screen, reveal, download (CSV/Excel/PDF), clipboard, storage/cache, print, email, external API or access log. Use a separate SQL projection per handling and destination. Screen rendering uses LOOKUP where allowed, exported artifacts use an existing or predeclared OUTPUT. Preserve real source IDs, transformation names and conditions. Supply other_info.frontend_usage with kind (screen|reveal|download|clipboard|storage|print|email|external_api|log), handling (raw|masked|conditional|derived|unknown), repository-relative source_file, line and optional end_line. Keep guard/log failure evidence in description. Never include samples or credentials. Re-read mappings and preview_semantic_schema(view=protection) for input_reasons, final_uses and final_use_unmapped. No use found is not proof of safety.

## Residual risk review

Before and after changing a design, code, access or output, read the live security_findings_guide. Paginate beyond_list_security_findings across statuses. Match source_file, owner, transformation IDs and attribute IDs through final uses. Inspect risk_state, review_state and review_reasons separately. Include accepted risks in the handoff with display_key, exposure, scope, safeguards, reviewer and expiry. Treat missing evidence or REVIEW_REQUIRED as an outstanding check. Recheck each sink, authorization and audit behavior. Record changed source fingerprints and scope, rescan and verify the saved status. Mask evidence. Never grant, renew or suppress acceptance on your own.

A screen mask does not protect a separate raw export. Record a reproducible observation once using a stable rule, file and symbol. Bind owner, source, via, sink and specific attribute_ids. Record the source revision and the actual analysis scope. Distinguish a confirmed flow from a suspected policy violation. An incomplete scan cannot close findings. An accepted risk missing from a complete scan still requires review.

For an explicitly authorized human decision only, use beyond_modify_security_finding with status ACCEPTED_RISK, status_reason, review_scope, compensating_controls and future accepted_until (epoch ms). Never pass manual fields to scans. Read back the finding, verify actor, branch, linked evidence and current review_state. An expired or legacy approval, changed conditions or missing baseline require review. Older runtimes without review_state cannot establish current acceptance. Report the next action, the responsible party if known and remaining uncertainty. Never infer new approval from earlier acceptance.

### Review a finding through remediation

1. Read the current security_findings_guide and paginate beyond_list_security_findings. Verify project, branch, source revision, risk and review states. Keep accepted and unmapped observations visible.
2. Read beyond_preview_semantic_schema with view=protection. Match risk_paths by finding_id. Only the stored targets are direct evidence. Use link_indexes against this same response's links. comparison_link_indexes identify other recorded final uses of the same immediate input. Check conditional_screen_raw_download and masked_screen_raw_download separately. Confirm actual display, export, roles and audit outcomes in code. Missing mappings, branch_mismatch, missing_attribute_ids or truncated results require further checks. Never infer safety or runtime exposure from a path alone.
3. For requested remediation, reuse active development_items. Otherwise verify an active or draft plan, then use beyond_create_development_items with dev_status DRAFT, other_info.security_finding_id set to the verified finding_id and completion_conditions covering design changes, implementation and role-specific output checks. Preserve the association on updates. Do not copy sensitive values into plans.
4. DONE does not resolve a finding. Recheck the changed code and design. Report source revision, branch, rule and file coverage. Use beyond_record_security_scan with complete=false for incomplete checks. Reconcile absence only for successfully rechecked complete scope. Re-read risk and review states before reporting the result. Do not grant or renew acceptance on the user's behalf.

### Trace beyond the protection list

- If a direct target is missing, a trace stops early, or coverage matters, use beyond_preview_semantic_schema with project_id, view=risk_path and the verified active finding_id. To isolate one field use its direct risk_attribute_id. Read all transport pages first, then follow risk_paths[finding_id].next_cursor with risk_cursor and the identical scope until null. Restart on a stale cursor. Indexes are local to one page. Never report a partial trace as complete.
- Read field_checks for each direct field. NOT_IN_DESIGN requires checking the branch and removed or replaced fields. NO_MAPPING means no explicit transformation mapping, including cases with only a nested container. USE_UNVERIFIED requires tracing actual consumption beyond mapped outputs. USE_RECORDED means a final use was recorded on at least one directed path. Verify all relevant sinks, authorization and handling in code before concluding. A comparison link is context only.
- An outside_protection field still exists in the design. Never assign a protection level, approve risk or close a finding from reachability. Return specific missing evidence and the next code or design check. Only view=protection supplies an apply token.

### Verify a missing design flow against source

1. Read all relevant risk_path pages and the current schema, including existing transformations. Use code_review as a lead only. Resolve the active project, branch, source commit and affected field IDs. Inspect authorized repository files locally through callers, helpers, formatters, exports and storage. Avoid raw values and secrets.
2. NO_MAPPING means no design edge. INPUT_UNRESOLVED means an assignment needs inspection. CONSTANT_WRITE identifies a literal assignment without a source field. Never invent a source for a constant. USE_UNVERIFIED means final handling still needs evidence. If the source, permissions, scope or existing fields are insufficient, report the gap.
3. For one verified missing mapping call beyond_review_risk_transformation in preview mode with project_id, branch, processor_id, transformation_name, SQL lineage notation, finding_ids, source_revision (full Git commit for clean code or SHA-256 of the reviewed snapshot) and locations (relative source_file and 1-based line, optional end_line). Attach other_info.frontend_usage only for verified final uses. Describe partial coverage. Review links, writes, field changes and declaration gaps. Never substitute a direct write for a preview on older servers.
4. Only for authorized registration, independently recheck the source revision and scope. Repeat the same request with mode apply and preview_hash. Refresh a stale preview. The server checks the design, not local files. Re-read transformations, risk_path and protection. Report remaining gaps, including uncertain execution and accepted risks. Never change approval, close a finding, or claim runtime protection based on mapping alone.

### Generated outputs

Use the [interface review procedure](ontology.md#before-generating-an-interface-mcp-32100) for every generated output and AI recipient. Review distinct subject, grouping and filters, combined sensitivity, minimum group size and exact processor contract. Preserve signed disclosure and execution constraints during updates. An unknown threshold or unverified function prevents immediate generation. Withheld counts remain unknown.

### Evidence-backed security proposals (MCP 3.2.105+)

1. Confirm the live tool schema and project/branch, review confirmed business rules and the actual BE dependencies, transformation inputs, final consumers, security findings and deployment boundaries. Run `beyond_review_generation` on the proposed parts first. Respect metadata authorization. A redacted result grants no further access.
2. Inspect authorized source files at a clean immutable revision. Compare field mappings, write paths, exposure, masking, exports, AI destinations and runtime configuration. Record file-relative paths, 1-based lines and SHA-256 of exact file bytes. Never send source text, secrets, personal values or absolute paths in a proposal. A route in code does not establish the deployed boundary. Explicitly identify assumptions and unresolved inputs. Do not downgrade protections, equate encryption with masking or invent a transformation to obtain A.
3. Reuse the exact `project_id`, `branch`, `parts` with an optional `security_proposal` object. Use the current report's `revision`, a lowercase Git `source_revision` (40/64 hex), `sources` keyed by reference ID with `path,line,sha256`, and `items` with `kind,id,values,reason,evidence`. Use actual BE IDs, a reason per item, and a nonempty evidence array of source reference IDs. Attribute values use pii_data_type, pii_level, encryption_level, sensitivity_level and cia_classification. Model values use exposure_level and affect the whole model. Provide `rules` as one linked confirmed RULE or CONSTRAINT code per independent plan in order. Provide `policy` with policy_id, endpoints, restrictions, reason and evidence for one new restrictive project SELECT policy on shared destinations. Explicitly justify each boundary route and denied channel. Use separate proposals for unrelated scopes.
4. Call `beyond_review_generation` with this JSON to simulate only. Deliver the same request JSON for a human to open in BE. Explain residual blockers and project-wide impact. Never supply a reviewer token, approve, auto-apply, or treat readiness as execution permission. Recheck changed source, design, policy or scope. Individual release review, current Gateway policy and signed deployment remain mandatory.

### Source-backed input lineage (MCP 3.2.106+)

Read the live definition of `beyond_update_semantic_expressions`. Inspect the current transformation, full INPUT path, caller and consumer, working branch, current exposure and source revision. Use a separate origin-only batch on the existing project and transformation IDs. Keep semantic expressions and parser output unchanged. Supply the following fields under `updates`.

- Each entry has `kind=transformation`, `id` and `input_origins`. Each origin has `part` (projections or assignments), `target_attribute_id`, `kind`, `source_revision` (full lowercase Git revision), `expression_sha256` (exact UTF-8 raw_expression) and `evidence` containing 2–8 distinct repository-relative `path`, one-based `line` and whole-file `sha256` objects. To supersede an existing proof, supply its previous_sha256 (SHA-256 over sorted compact UTF-8 JSON of input_origin_v1). Never send source text, raw SQL, samples or secrets.
- generated covers a supported input-free generator candidate. Inspect both the call and implementation for hidden data inputs. A name alone is insufficient. Do not certify a derived ID, aggregate or expression with business inputs.
- parameter needs `source_attribute_id` for the exact INPUT leaf of the same processor. Follow its owner, nested path, call-site arguments and actual binding. Preserve all incoming edges and restrictions. Never guess by a duplicate basename.
- entry documents a single INPUT-to-INPUT request assignment from a UI to a different processor. Supply its UI input `source_attribute_id`, user input control, request construction and prefill/selection evidence. Verify there are no other writers. Check displays, reveals and exports separately. This records the input boundary only.
- Re-read each changed item, check semantic sync, risk paths and protection view. Inspect input_origins, input_reasons and other writers separately. A stale binding, unresolved contributor or missing authorization must block the affected plan. When making a security proposal, include all reachable origin anchors unchanged in sources at the same revision. Verify them locally before human review. Refresh and sign the Gateway release after review. Do not grant access, mark project-wide alignment or close findings on the strength of origin evidence.

## INSERT parameter lineage (MCP 3.2.136+)

Verify sensitivity_level and effective_sensitivity_level, PII type and level, CIA and the full set of required encryption methods for each INPUT → calculated OUTPUT → destination. A newly generated port may inherit stronger restrictions. Multiple methods cannot be ranked. Existing declarations are preserved. A declaration_gap, incomplete path or recovered bind requires review before Instant execution or AI transmission. Classification metadata never proves runtime encryption.

## Reviewing existing design evidence

MCP 3.2.137+ | Use beyond_preview_design_review(project_id, branch, items) on a working branch with full project access. Use kind=lineage, id=INSERT transformation ID and output_id=OUTPUT attribute ID. Compare every operand occurrence, original SQL, destination and current classifications against independent evidence. With explicit reviewer authorization only, use beyond_apply_design_review with the same identity, preview review_hash, decision=confirm or revoke and a non-secret evidence reference. Never send credentials or personal values. Malformed, ambiguous, unauthorized or stale requests must stop. One item per transformation per batch. Never recreate or edit ~bind IDs. Re-read both physical directions and protection. Review validity is recomputed from current evidence. Treat stale, revoked or unresolved inputs as unverified. Distinguish response_complete, traversal_complete and path_status. Design confirmation does not grant runtime, AI or disclosure rights.
