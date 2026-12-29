# Verify server I/O against a confirmed design

Use this workflow when writing, changing, generating or accepting a server. A manifest describes the design. It cannot prove that an operation ran or authorize execution.

## Build-time discovery

1. Check the connected MCP version, tool list, live [manifest input contract](tools/beyond_export_io_manifest.json) and the be-io-verification guide. Read both SKILL.md and references/workflow.md through skills/list, skills/get and resources/read. If unavailable, use beyond_get_usage_guide with skill_io_verification and skill_io_verification_workflow. Require the complete guide and working export tool before generation. For changes to processor ports also load be-processor-io. Keep the current project and its assigned branch. Read the assigned confirmed revision with beyond_get_design_revision. Require the expected authority, full canvas access and an unchanged snapshot. A local confirmation cannot attest a remote assignment. Never silently rebase.
2. Call beyond_export_io_manifest during development or build only. Replace the synthetic values below with assigned identifiers. For definitions only, set language to manifest and both switches to false. With both scopes supplied, verify every processor belongs to the selected servers.

```json
{
  "project_id": "example_project",
  "branch": "example_branch",
  "expected_revision": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
  "server_model_ids": ["example_server"],
  "processor_ids": ["example_processor"],
  "environment": "test",
  "profile": "server_io_v1",
  "language": "all",
  "include_example": true,
  "include_logging_adapter": true
}
```

3. Accept a successful Desktop JSON string or server structuredContent. For paged results use beyond_get_result_page and verify exact indices, count, result identity, original tool, total UTF-8 length and pinned design and manifest fingerprints on every page. Reject mixed, repeated or missing pages. Use the trusted host assembler when available. Hash the exact UTF-8 manifest_json bytes. Recheck project, branch, environment, profile, revision and assigned scope. Verify each generated content digest, size and allowed language path against a trusted local generator. Reject absolute, duplicate, symlink or escaping paths. Never evaluate received strings as source during export.
4. Separate denial, changed revision, incomplete coverage and transport failure. Keep unresolved paths visible. Never turn status partial into completion. execution_authorized must remain false. A changed build or policy needs fresh bindings.

## Implementation checklist

- Reconcile route indices with BE IDs, port, transformation IDs and the actual code inventory. Inspect every external request and final response, both sides of cross-model Processor calls, all Processor–Entity reads and writes including same-model queries, and external or AI egress. Include any real boundary inside one model. Keep control-only and dynamic sites unresolved until proven. Keep client final-use analysis separate.
- Preserve input, lookup, output and entity ports. Distinguish query predicates, returned fields and changed rows. Cover every JOIN contributor and DELETE without a result. Check aliases, repeated operands, nested paths, collisions, null, missing, empty and omitted values. A mapping alone cannot prove the observed recipient.
- Compare declared and inherited PII, sensitivity, encryption methods, classification gaps and boundary policy. Encryption codes select distinct methods. Do not sort them as strength. Require explicit authorization for recipient, direction, purpose, channel and combined result. Enforce transmission constraints before send. Measure actual payload handling separately from log handling. Redacted logs cannot prove a masked response.
- Generate only server-side bindings. No runtime MCP calls, client SDK, design files in the browser, or storage credentials in code. Server-controlled E2E, debug or time-limited policy enables full scoped collection. Retain mandatory controls when collection is off. Never let inbound headers opt in. Before queuing, discard unknown names and values, secrets, SQL, headers and free text. The current v2 adapter omits values and records unknown payload protection. Never fabricate observations or insert raw values to fill missing evidence.
- Pin run, scope, generation, scenario, design, policy, merge tree and each service build and manifest separately before execution. Bind a distinct emitter identity per restart. Preserve transaction, parent, invocation, attempt and sequence across concurrent tasks. Retry a delivery with identical bytes and identity. A business retry gets a new attempt. Check batch receipts, loss counters and final markers independently.

## Acceptance

Use the dedicated verifier I/O contract on collector v2 records and independent, authenticated witnesses. Do not inject extended events into the legacy port CLI. Match expected slots including runs with zero events. Compare independent DB and egress observations with logged sites. Transaction finality requires a separate transaction check. Keep release and operating evidence separate. A blocked scenario needs proof of rejection and non-delivery.

Report the revision, generated bindings, tested sites, expected versus observed counts, missing observations, violations, unresolved paths, safe evidence references and the checker version. A known violation stays FAIL even if evidence is also missing. Insufficient proof stays UNVERIFIED. Input and execution errors are separate. PASS covers only the registered scenario. Do not infer deployment approval from a report, test string, diagram or storage acknowledgement.

## 3.2.141 delivery contract

Read beyond_get_context.integration for local capabilities; missing/unknown is not approval.
For server_io_v1 use the generated BatchSender behind one serialized bounded producer per
emitter. Use only ordinal observations, never raw values. Bind one test_run_id to run_id;
a retry of an entire test needs a new ID. Restart with a new approved emitter_id, batch
and sequence starting at 1. Never continue the previous emitter. Provide a workload-owned
transport with TLS, no redirects, bounded timeouts, no credential logging. POST identical
bytes on retry to /internal/io/batches/{batch}. Check the stored response, batch number
and request_sha256. Send X-IO-Final: 1 and X-IO-Lost-Count on the final batch only.
A 409 is a conflict, not a retry. Missing final, unavailable sender, crashes, lost events
or missing receipts are incomplete, never proof of no access. For strict grants use
GET /internal/io/receipt after closing. Keep the independently trusted witness separate.
Verify the receipt against every expected emitter with be-verifier and delivery_required=true.
A storage ACK is never authorization or proof of business commit. Require independent
evidence for asynchronous children and observation of sensitive egress.

For strict delivery set delivery_required=true on both workload grants and independent
plans. Fetch /internal/io/receipt?last_batch=N per emitter and attach the complete response
to the authenticated witness receipts. Require exact run, scope, emitter, build, manifest,
per-batch hashes and loss counts. Absent or quarantined streams cannot be certified.
Verify the configured HTTPS deployment origin with the operator before using
scripts/check_integration.py --be ORIGIN --web WEB_ORIGIN. Compare the renderer digest
and exact POST/DELETE preflights. Local metadata is not proof of deployed availability,
role mapping, user delegation, or revocation. Never include credentials in diagnostic URLs.
