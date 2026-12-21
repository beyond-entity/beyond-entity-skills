# Attribute classifications and security findings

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
