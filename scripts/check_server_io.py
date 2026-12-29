"""Test an explicitly trusted local source checkout with temporary MCP state."""
import argparse
import asyncio
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
import tempfile
from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client
from pydantic import RootModel

TOOL = "beyond_export_io_manifest"
ROOT = Path(__file__).resolve().parents[1] / "skills/beyond-entity/references"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


async def check_discovery(source, binary=None):
    from be_mcp_core.skill_registry import files_for

    with tempfile.TemporaryDirectory() as tmp:
        env = {"BE_DESKTOP_APP_SUPPORT_DIR": tmp, "HOME": tmp, "PYTHONDONTWRITEBYTECODE": "1"}
        params = StdioServerParameters(
            command=str(binary) if binary else sys.executable,
            args=[] if binary else ["-B", "-m", "be_desktop.main"],
            cwd=tmp if binary else str(source), env=env,
        )
        async with stdio_client(params) as pipes, ClientSession(*pipes) as client:
            init = await client.initialize()

            async def request(method, **params):
                wire = RootModel[dict]({"method": method, "params": params})
                return await client.send_request(wire, types.Result)

            entries = (await request("skills/list")).skills
            names = ("be-processor-io", "be-io-verification")
            uris = {str(r.uri) for r in (await client.list_resources()).resources}
            tools = {t.name: t for t in (await client.list_tools()).tools}
            gaps = []
            for name in (TOOL, "beyond_get_usage_guide"):
                local = json.loads((ROOT / "tools" / (name + ".json")).read_text())
                require(init.serverInfo.version == local["source_mcp_version"], "MCP version mismatch")
                if tools[name].inputSchema != local["inputSchema"]:
                    gaps.append(f"Desktop {name} input schema differs")
            workflows = tools["beyond_get_usage_guide"].inputSchema["properties"]["workflow"].get("enum", [])
            required_workflows = set()
            for name in names:
                required_workflows.update(files_for(name))
                entry, = [v for v in entries if v["frontmatter"]["name"] == name]
                require((await request("skills/get", uri=entry["uri"])).skill == entry, "skill changed")
                for workflow, resource in zip(files_for(name), entry["resources"], strict=True):
                    require(resource["uri"] in uris, "missing workflow")
                    obj, = (await client.read_resource(resource["uri"])).contents
                    result = await client.call_tool("beyond_get_usage_guide", {"workflow": workflow})
                    text = json.loads(result.content[0].text)["data"]["text"]
                    require(text == obj.text and TOOL in text, "missing or inconsistent guidance")
                    require("sha256:" + sha256(text.encode()).hexdigest() == resource["digest"], "digest")
            print("stdio discovery and fallback OK", init.serverInfo.version, sorted(required_workflows), flush=True)
    if not required_workflows.issubset(workflows):
        gaps.append("Desktop guide workflow enum incomplete")
    if gaps:
        raise SystemExit("; ".join(gaps))
    print("Desktop published constraints OK")


def check_pages():
    from be_mcp_core.io_delivery import assemble, generate, canonical, Export

    args = json.loads((ROOT / "server-io.md").read_text().split("```json")[1].split("```")[0])
    q = Export.model_validate(args).model_dump()
    pin = {k: q[k] for k in ("project_id", "branch", "profile", "environment")}
    pin["design_revision"] = q["expected_revision"]
    scope = {k: q[k] for k in ("server_model_ids", "processor_ids")}
    manifest = dict(format="be.io.manifest/v2", pin=pin, scope=scope, unresolved=["synthetic"],
                    routes={"r": {"flat_keys": {"필드": 0}}})
    raw = canonical(manifest)
    digest = sha256(raw.encode()).hexdigest()
    stamp = dict(manifest_sha256=digest, design_revision=q["expected_revision"])
    data = dict(**stamp, manifest_json=raw, manifest_bytes=len(raw.encode()), status="partial",
                generated_files=generate(manifest, digest, q), execution_authorized=False,
                unresolved=manifest["unresolved"])
    wire = canonical(dict(success=True, data=data))
    parts = [wire[:len(wire)//2], wire[len(wire)//2:]]
    pages = [dict(success=True, data=dict(delivery="paged", original_tool=TOOL,
                  operation_status=dict(io_export=stamp), page_index=i, page_count=2,
                  total_bytes=len(wire.encode()), paging=dict(result_id="one"), page_content=part))
             for i, part in enumerate(parts)]
    require(assemble([canonical(pages[0]), dict(structuredContent=pages[1])], args) == data, "pages")
    cases = [[], pages[:1], pages[::-1], pages + pages[:1], [pages[0], pages[0]]]
    for k, v in (("paging", {"result_id": "other"}), ("total_bytes", 1),
                 ("operation_status", {"io_export": {}}), ("original_tool", "wrong")):
        changed = deepcopy(pages)
        changed[1]["data"][k] = v
        cases.append(changed)
    bad = deepcopy(data)
    bad["generated_files"][0]["path"] = "../escape"
    cases.append([dict(success=True, data=bad)])
    for case in cases:
        try:
            assemble(case, args)
        except ValueError:
            continue
        raise ValueError("invalid export accepted")
    print("page assembly OK, rejected", len(cases), "invalid exports")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--binary", type=Path, help="Verify this trusted standalone Desktop build")
    args = parser.parse_args()
    source = args.source.resolve(strict=True)
    binary = args.binary.resolve(strict=True) if args.binary else None
    sys.path.insert(0, str(source))
    check_pages()
    asyncio.run(check_discovery(source, binary))
