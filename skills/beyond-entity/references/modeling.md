# Models, entities and relationships

## Arrange a saved ERD canvas

1. For a request to arrange tables, check that the connected `beyond_set_canvas_layout` schema advertises `recalculate.algorithm=erd`. Check the actual remote runtime separately. Use only an authorized tabular entity-model canvas. For an application screen or a rendered architecture diagram use the corresponding workflow.
2. Read `beyond_get_canvas` with `canvas_id`, `include_relationships=true` and `include_diagram_info=true`. Retain both sheets for comparison. Resolve the core tables to distinct entity IDs present on this canvas. Omit `anchor_entity_ids` for automatic selection by distinct connected neighbors per model. Anchors guide placement and can move. They do not limit the set of moved boxes.
3. This write replaces positions across the selected sheets. Preserve manual layouts unless rearrangement was requested. Use `logical_only` or `physical_only` for one sheet. The default `both` updates both. Do not mix recalculation with explicit models or coordinates. ERD ignores spacing overrides. For example, substitute the returned IDs in this logical-only request.

```json
{"canvas_id":"<canvas_id>","recalculate":{"algorithm":"erd","target":"logical_only","anchor_entity_ids":["<entity_id_1>","<entity_id_2>"]}}
```

4. Models are arranged separately using relationships drawn on the canvas. Cross-model links cannot pull tables together. Check the write result and read the canvas again, including after an interrupted response. Compare the model offsets and model-relative entity positions, entity IDs and untouched sheet. Report the canvas, sheets, chosen or automatic anchors and any missing placements. Do not infer a new relationship from proximity.

Follow [Security design completion](security.md) for both design and extraction. Review exposure, criticality, PII type/level, encryption, sensitivity and all CIA fields, including nested processor IO. Check security_input_warning and security_review even if schema.yaml is current. Report unresolved fields separately.


## Select a supported model

Read live `design_navigation_guide` through `beyond_get_definitions`, then only `model_design_guide:<selected_type>`. The global catalog is distinct from an existing model's `acceptable_entities` / `acceptable_processors`: the latter are creation allowlists for that model. For remote projects, active remote definitions take precedence over a local source snapshot.

Use the verified technology. For example, React architecture uses `react_application`; browser workflow models may use `webapp`, and application UI workflows may use `app`. Do not add Tauri unless requested or verified. Framework backends use their registered application model. Messaging uses the appropriate RabbitMQ/Kafka model. `general_system` is for applicable generic boundaries, not a substitute for checking a supported framework.

Read the model's returned storage guide and selected entity/processor type guide before creation. These contain storage-specific data types, naming, allowed types, default fields and IO policy. Only load the technology manuals required for the task. Do not copy all storage types into a new project.

## Names and evidence

Logical names (`model_name`, `entity_name`, `attribute_name`, `processor_name`) express business meaning in the user's language. Physical names (`database_name`, `table_name`, `column_name`, `module_name`) match verified code/storage conventions. Do not change physical names to accommodate a parser.

For code extraction, verify framework, class, route and subtype from source/configuration. Preserve class tracing metadata where appropriate (`package_name`, `qualified_class_name`, `source_file`); avoid guessing from naming alone. Read selected-type guides for class-versus-operation semantics.

## Create or update entities

`beyond_create_entities` accepts `model_id` and `entities`, where each item has `entity_info` and optional `attributes` / `constraints`. `entity_info` requires `entity_name`, `table_name`, `entity_storage_type`; attribute creation requires `attribute_name`, `column_name`, `data_type`. Read the [exact schema](tools/beyond_create_entities.json) before constructing optional fields.

Storage default fields may be auto-created; supplied root fields with matching physical names take precedence. Read returned `attributes`, `auto_created_attributes`, `auto_created_attribute_ids` and `auto_created_constraints`. Do not separately recreate default fields, PKs or defaults that the server already created. Existing entities and type changes are not automatically backfilled.

Hierarchy names in a creation batch resolve within their documented scope. Use verified parent IDs for later additions when supported; preserve nested object/array structure. Follow catalog data types, dimensions and nested-type metadata. For vector indexes use the selected catalog/constraint rules (for pgvector similarity: `cosine`, `l2`, `inner_product`). Attribute security has a [separate contract](security.md).

Each entity is atomic but a batch can partially succeed. Inspect the complete created/failed lists and retry only failures. Re-read saved objects and constraints before reporting completion.

## Relationships and deletion

For PostgreSQL schemas in the same design database, use the child model_id and set parent_model_id per relationship or as a batch default. Omit it for local edges. Verify the database identity and both schemas before writing. Require all-canvas write access. Read back both endpoint models and the ordered FK pairs through design tools. Cross-model edges have no canvas drawing.

Prefer explicit `parent_entity_id` / `parent_attribute_ids` and `child_entity_id` / `child_attribute_ids` after checking the [relationship tool schema](tools/beyond_create_relationships.json). Parent owns the complete PK; child owns the FK. Preserve pair ordering. Legacy `from` / `to` names have surprising direction and alias semantics; never infer their meaning from prefixes.

For verified business entities, set entity_info.semantic_expression to YAML text with
version 1 and concept. Use role to distinguish different representations of a concept.
For relationships, set semantic_expression on each beyond_create_relationships item
to YAML with predicate from child to parent and optional inverse. Resolve both ends
from the live BE relationship. Do not duplicate subject, object, keys or cardinality.
Keep technical entities and uncertain predicates unset. Reuse the project vocabulary.

See [Ontology](ontology.md) for YAML examples, evidence and update rules.

Choose optionality/identifying semantics explicitly using `relationship_type`; cardinality alone is insufficient. Check whether missing child columns will be auto-created and reuse existing verified columns when intended.

`on_delete` / `on_update` are reference metadata in `other_info`; BE does not execute or guarantee the referential actions. They can inform separately verified DDL/code generation.

Before deleting objects, attributes, constraints or models, read current dependents and the specific cascade contract. Apply only the requested deletion scope, inspect deletion receipts/failures, then re-read remaining objects. Do not silently recreate retained historical data or clean unrelated records.

## CHECK constraints, options and transitions

- Store each SQL predicate once on its Check constraint using check_expression and the complete ordered set of referenced attributes. Keep constraint IDs, attribute IDs and the expression together. Never put a predicate in enum_values, even for IN. Never infer a CHECK from a list of labels.
- Use enum_values only for explicitly declared comma-separated choices. A pill presentation or a candidate label is not an approved value list, transition or authorization. Read the applicable confirmed STATE definitions, including allowed and forbidden references, guards and scope. If unknown or conflicting, block generated actions and request clarification. Never derive transitions from ordering, comparison expressions or observed history.
- Before generation read beyond_get_model with detail_level=full and include_constraints_and_indexes=all, then inspect statistics.domain_review and each entity's domain_review. Use beyond_get_entity for the affected IDs. Compare check_expression and all linked columns with the source DDL. A missing report on an older runtime is not evidence of a clean model.
- In beyond_export_ontology, compare domain_review.checks, declared_enums (attributes with explicit choices), state_candidates and findings. Inspect transition_review.edges, revisions and conflicts separately. Never authorize an operation from an edge. Check role and current state at execution.
- Quarantine enum_review_required fields. The stored_value in domain_review.issues is diagnostic evidence only. Reconcile missing, ambiguous and legacy expressions with DDL and existing choices before any change. Do not delete or migrate values automatically. Re-read and compare IDs, expressions, explicit options and STATE references after authorized changes.

## Reviewing existing design evidence

For existing unbound CHECKs use kind=check, id=constraint ID. Compare expression and all attribute_ids against independent DDL/catalog references; use decision=bind with explicit ordered attribute_ids, review_hash and evidence only after authorization. Never invent or drop predicates. For legacy_check require distinct confirmation of the stored predicate, unchanged linked IDs in order and decision=promote. Preserve enums and STATE transitions separately. Re-read domain_review. Reject incomplete or ambiguous matches. Review 1-200 items atomically. Use physical_data_type for code, display_data_type for presentation, data_length and decimal_points for precision. Keep the legacy data_type for compatibility. Explicitly clear incompatible dimensions when changing a type.

### Physical FK naming
Keep relationship_name and semantic_expression for meaning. Omit constraint_name to allocate FK_parent_child_01, _02, ... within the child table, including earlier successes in the batch. Explicit names must be unique, unquoted identifiers (PostgreSQL max 63 UTF-8 bytes). Check each failed item before retrying.
For existing duplicates, read beyond_get_model including relationships and all constraints. Match working FK ID, child and ordered mappings, never infer ownership from names. Use beyond_rename_fk_constraints with project_id and 1–100 changes containing relationship_id, constraint_id, expected_name, new_name. Preview first, then with authorization repeat the same ordered list with apply=true and the returned preview_hash. Requires write and full canvas access. Any conflict stops the batch. Re-read mappings, names and DDL. Never delete and recreate a relationship to rename it. This edits design metadata only, not live SQL.

### PostgreSQL filters and FK cardinality
- For PostgreSQL Unique or Index in beyond_create_entities or beyond_add_constraints, preserve key order and put the partial predicate in other_info.where. Use exact local column names, IS [NOT] NULL, comparisons or [NOT] IN with simple literals, joined by AND/OR. Omit where for global keys. Never drop an unsupported predicate. Re-read all constraints, inspect exported WHERE and test rows inside and outside the filter. Never infer global 1:1 or an FK parent key from partial uniqueness.
- To change an existing mandatory FK in place, read both models, ordered mappings, child keys and affected semantics. Preview beyond_change_relationship_types(project_id, changes=[{relationship_id, expected_type, new_type}]) with one_to_one_mandatory or one_to_many_mandatory. Review unconditional_keys and conditional_keys. A declaration never adds or removes physical uniqueness. A move to 1:1 requires an unconditional child PK/Unique. No identifying or optional conversion. With explicit approval send the original changes plus apply=true and preview_hash. On stale state preview again. Verify IDs, names, mappings, semantic evidence, geometry and dependent joins after the edit. Never delete/recreate as a fallback.

### Relationship wording (3.2.151+)
For existing relationships, read both texts by ID before using beyond_update_semantic_expressions. Send kind=relationship, id, nonempty relationship_description and complete semantic_expression YAML, plus expected containing the exact previous relationship_description and semantic_expression (including nulls). Preserve predicate, inverse and evidence unless explicitly revised. Stale pairs abort the batch. Re-read both texts and check keys, mappings and type. Never recreate the relationship to edit its wording.

### Combined cardinality and wording review
For an atomic type and wording change on MCP 3.2.152+, use beyond_change_relationship_types with relationship_id, expected_type, new_type, separate relationship_description and complete semantic_expression YAML plus expected containing both original texts verbatim (including nulls). Review both texts independently, key restrictions and mapping. Never copy one text into the other automatically. Apply only the original changes with apply=true and preview_hash. Re-read after conflict or lost response. Never split this operation into multiple writes.

### Ordered UNIQUE references
MCP 3.2.153+ PostgreSQL beyond_create_relationships: read keys with beyond_get_model (full, include_constraints_and_indexes=all). Default parent PK, or set parent_constraint_id to a plain unconditional Unique. Send explicit attribute_mappings in declared parent order, never sort. For one_to_one_optional require child_unique_constraint_id for an existing unconditional UNIQUE matching the ordered FK or (3.2.156+) a nonempty strict subset of FK columns. Keep every mapping and the original key ID. Never add a redundant index. Reject predicates and extra columns. This limits complete references to one child, without requiring a child. For mixed nullable and required parts use an optional relationship with explicit match_type=SIMPLE. Any NULL skips the tuple check, independent NOT NULL and other constraints still apply. Never use a partial key or override nullability. Re-read IDs, mappings and flags.

For a PostgreSQL relationship set requiring all-or-none creation or a preserved schema, check that beyond_apply_physical_changes supports kind=Relationship (3.2.157+). Use a separate relationship-only transaction, semantic_mode=preserve and explicit existing pairs. Compare existing vs additional evidence and retain planned_relationships. Apply only after review with the unchanged request and preview_hash. On a lost response compare all planned IDs and mappings to working models before retrying. Never substitute individual creation or auto-refresh. Reassess conflicting business wording separately.

## Current and retired relationship evidence

MCP 3.2.158+: use beyond_get_ontology_view (view=evidence, detail=compact) and mapping for each relationship. Compare be_evidence against beyond_get_model by relationship ID, endpoints, scoped claim and ordered child/parent pairs. evidence is a display representative, never approval. evidence_history and authored_evidence are not current FK mappings. Keep all live alternatives. If missing, stale, ambiguous or unresolved, stop automatic joins and request review. Preserve mode does not publish a refresh. Re-preview older batches and revalidate schema-bound plans after a refresh.
