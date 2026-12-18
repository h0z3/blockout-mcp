"""blockout-mcp: read-only MCP server for the free CC0 low-poly asset library.

Serves search, asset details, families, and ready-made scenes. The catalog and
GLB files come from the public site (BLOCKOUT_SITE, default https://blockout-lowpoly.web.app),
so this package holds no models.

Run:  python blockout_mcp.py [port]        (MCP at http://127.0.0.1:<port>/mcp)
"""
import json
import os
import sys
import time
import urllib.request
from typing import Any

import uvicorn
from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

SITE = os.environ.get("BLOCKOUT_SITE", "https://blockout-lowpoly.web.app").rstrip("/")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", "8792"))
HOST = os.environ.get("BLOCKOUT_HOST", "127.0.0.1")
CACHE_SECONDS = 600
_cache: dict[str, Any] = {}


def _get(path: str) -> Any:
    """Fetch and cache one JSON file from the site."""
    hit = _cache.get(path)
    if hit and time.time() - hit[0] < CACHE_SECONDS:
        return hit[1]
    with urllib.request.urlopen(f"{SITE}/{path}", timeout=20) as r:
        data = json.load(r)
    _cache[path] = (time.time(), data)
    return data


def items() -> list[dict]:
    return _get("catalog.json")["items"]


def scenes() -> list[dict]:
    return _get("scenes/scenes.json")


def url(path: str) -> str:
    return f"{SITE}/{path.lstrip('/')}"


def card(i: dict) -> dict:
    return {"id": i["id"], "name": i.get("name") or i["id"].replace("_", " "), "family": i["family"],
            "dims_m": i["dims_m"], "faces": i["faces"], "glb_url": url(i["glb"]),
            "thumb_url": url(i.get("thumb") or i["png"])}


mcp = MCPServer(
    "blockout",
    instructions=(
        "Free CC0 low-poly 3D assets for previz and scene building. All models are GLB, in meters, origin at the "
        "floor center (min z = 0), front facing -Y, under 500 faces. Workflow: blockout_search_assets to find an "
        "asset; blockout_get_asset for its size and glb_url. Whole sets: blockout_list_scenes, then blockout_get_scene."
    ),
)
RO = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False)


@mcp.tool(name="blockout_search_assets", annotations=RO)
def search_assets(query: str = "", family: str | None = None, min_height_m: float | None = None,
                  max_height_m: float | None = None, limit: int = 20, offset: int = 0) -> dict[str, Any]:
    """Find assets by words (matched against id, name and family), optionally by family and height.

    Args:
        query: words such as "wooden chair" or "tree"; empty lists everything
        family: exact family name, e.g. "chair"
        min_height_m / max_height_m: height range in meters (dims_m[2])
        limit: 1-100
        offset: paging offset
    """
    words = [w for w in query.lower().split() if w]
    out = []
    for i in items():
        if family and i["family"] != family:
            continue
        h = i["dims_m"][2]
        if min_height_m is not None and h < min_height_m:
            continue
        if max_height_m is not None and h > max_height_m:
            continue
        hay = f'{i["id"]} {i.get("name", "")} {i["family"]}'.lower()
        if words and not all(w in hay for w in words):
            continue
        out.append(i)
    limit = max(1, min(limit, 100))
    page = out[offset:offset + limit]
    return {"total": len(out), "offset": offset, "results": [card(i) for i in page]}


@mcp.tool(name="blockout_get_asset", annotations=RO)
def get_asset(asset_id: str) -> dict[str, Any]:
    """One asset: size, faces, params and glb_url."""
    for i in items():
        if i["id"] == asset_id:
            return {**card(i), "params": i.get("params", {}), "variants": i.get("variants"),
                    "colors": i.get("colors"), "png_url": url(i["png"])}
    return {"error": f"unknown asset_id '{asset_id}'", "next": "blockout_search_assets to find the right id"}


@mcp.tool(name="blockout_list_families", annotations=RO)
def list_families() -> dict[str, Any]:
    """Families in the library with how many assets each has."""
    counts: dict[str, int] = {}
    for i in items():
        counts[i["family"]] = counts.get(i["family"], 0) + 1
    return {"families": [{"family": f, "assets": n} for f, n in sorted(counts.items())]}


@mcp.tool(name="blockout_list_scenes", annotations=RO)
def list_scenes() -> dict[str, Any]:
    """Ready-made scenes (a street, a café, a living room...) as one GLB each."""
    return {"scenes": [{"id": s["id"], "title": s["title"], "about": s["about"], "kit": s.get("kit"),
                        "glb_url": url(s["glb"]), "cover_url": url(s["cover"])} for s in scenes()]}


@mcp.tool(name="blockout_get_scene", annotations=RO)
def get_scene(scene_id: str) -> dict[str, Any]:
    """One scene: its GLB url and the assets it uses."""
    for s in scenes():
        if s["id"] == scene_id:
            return {"id": s["id"], "title": s["title"], "about": s["about"], "glb_url": url(s["glb"]),
                    "cover_url": url(s["cover"]), "assets": s.get("assets", [])}
    return {"error": f"unknown scene_id '{scene_id}'", "next": "blockout_list_scenes"}


def build_app():
    app = mcp.streamable_http_app(stateless_http=True, json_response=True, host=HOST)
    return app


if __name__ == "__main__":
    print(f"blockout-mcp on http://{HOST}:{PORT}/mcp  (assets from {SITE})", flush=True)
    uvicorn.run(build_app(), host=HOST, port=PORT, log_level="warning")
