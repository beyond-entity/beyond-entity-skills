#!/usr/bin/env python3
"""Validate portable links, self-contained schema refs and exported source receipts."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "beyond-entity"
REF = SKILL / "references"


def local_refs(node: object):
    if isinstance(node, dict):
        if isinstance(node.get("$ref"), str):
            yield node["$ref"]
        for key, child in node.items():
            if key not in {"example", "examples", "default", "const", "enum"}:
                yield from local_refs(child)
    elif isinstance(node, list):
        for child in node:
            yield from local_refs(child)


def validate(source: Path | None = None) -> dict:
    body = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert body.startswith("---\nname: beyond-entity\ndescription: "), "Invalid Skill frontmatter"
    assert "[TODO" not in body, "Unfinished Skill scaffold"
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        for raw in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if "://" in raw or raw.startswith("#"):
                continue
            target = (path.parent / unquote(raw.split("#", 1)[0])).resolve()
            assert target.is_relative_to(ROOT), f"Nonportable link: {path}: {raw}"
            assert target.is_file(), f"Broken link: {path}: {raw}"

    provenance = json.loads((REF / "source-provenance.json").read_text())
    if source is not None:
        source = source.resolve(strict=True)
        for relative, expected in provenance["source_file_sha256"].items():
            target = (source / relative).resolve(strict=True)
            assert target.is_relative_to(source)
            assert hashlib.sha256(target.read_bytes()).hexdigest() == expected, f"Source drift: {relative}"
    if "be_core/erd_layout.py" in provenance["source_file_sha256"]:
        layout = json.loads((REF / "tools/beyond_set_canvas_layout.json").read_text())
        recalc = layout["inputSchema"]["properties"]["recalculate"]["properties"]
        assert "erd" in recalc["algorithm"]["enum"]
        assert recalc["anchor_entity_ids"]["uniqueItems"] is True
        assert "anchor_entity_ids" in (REF / "modeling.md").read_text()
        assert "erd_layout" in (REF / "guides/design_navigation_guide.json").read_text()
    if (REF / "tools/beyond_export_io_manifest.json").is_file():
        for name in ("io_codegen", "io_manifest", "io_delivery"):
            assert f"be_mcp_core/{name}.py" in provenance["source_file_sha256"]
        for name in ("app/routers/io_collector.py", "be_mcp_core/skill_protocol.py",
                     "be_mcp_core/skill_registry.py", "be_mcp_core/skill_discovery.py",
                     "be_mcp_core/skills/be-io-verification/SKILL.md",
                     "be_mcp_core/skills/be-io-verification/references/workflow.md",
                     "be_mcp_core/skills/be-processor-io/SKILL.md",
                     "be_mcp_core/skills/be-processor-io/references/workflow.md"):
            assert name in provenance["source_file_sha256"], name
        if source is not None:
            for folder in ("be_mcp_core", "be_server/services", "app/routers", "be_desktop"):
                for path in (source / folder).glob("io_*.py"):
                    assert path.relative_to(source).as_posix() in provenance["source_file_sha256"], path
        for name in ("implementation", "processors", "security"):
            assert "server-io.md" in (REF / f"{name}.md").read_text()
        assert "server-io.md" in body
        guide_text = (REF / "server-io.md").read_text()
        usage = json.loads((REF / "tools/beyond_get_usage_guide.json").read_text())
        workflows = usage["inputSchema"]["properties"]["workflow"]["enum"]
        for workflow in ("skill_io_verification", "skill_io_verification_workflow"):
            assert workflow in workflows and workflow in guide_text, workflow
    tools = list((REF / "tools").glob("*.json"))
    assert len(tools) == provenance["public_tool_count"], "Tool count differs"
    output_count = 0
    for path in tools:
        tool = json.loads(path.read_text())
        assert path.stem == tool["name"], f"Tool identity mismatch: {path}"
        assert tool["source_mcp_version"] == provenance["source_mcp_version"]
        assert isinstance(tool["inputSchema"], dict), f"Missing input schema: {path}"
        output_count += int(tool["output_schema_declared"])
        assert tool["output_schema_declared"] == (tool["outputSchema"] is not None)
        for field in ("inputSchema", "outputSchema"):
            schema = tool[field]
            if schema is None:
                assert tool.get("output_contract_note"), f"Unexplained output gap: {path}"
                continue
            for ref in local_refs(schema):
                assert ref.startswith("#/"), f"Non-local schema ref: {path}: {ref}"
                value = schema
                try:
                    for part in unquote(ref[2:]).split("/"):
                        part = part.replace("~1", "/").replace("~0", "~")
                        value = value[int(part)] if isinstance(value, list) else value[part]
                except (KeyError, IndexError, ValueError, TypeError) as exc:
                    raise AssertionError(f"Unresolved {field} ref: {path}: {ref}") from exc
    assert output_count == provenance["declared_output_schema_count"]
    guides = list((REF / "guides").glob("*.json"))
    assert len(guides) == provenance["selected_guide_count"]
    for path in guides:
        guide = json.loads(path.read_text())
        assert guide["guide_id"] == path.stem
        digest = hashlib.sha256(json.dumps(guide["content"], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]
        assert digest == guide["guide_revision"], f"Guide revision mismatch: {path}"
    for relative, expected in provenance["generated_file_sha256"].items():
        path = (ROOT / relative).resolve()
        assert path.is_relative_to(ROOT)
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, f"Export drift: {relative}"
    return {"tools": len(tools), "declared_output_schemas": output_count,
            "undeclared_output_schemas": len(tools) - output_count,
            "guides": len(guides), "skill_lines": len(body.splitlines()),
            "source_mcp_version": provenance["source_mcp_version"]}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, help="Also verify the original beserv source digests")
    print(json.dumps(validate(parser.parse_args().source), ensure_ascii=False, indent=2))
