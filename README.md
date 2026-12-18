<div align="center">

# blockout-mcp

**Free low-poly 3D assets for AI agents, one MCP call away.**

> **Hosted endpoint is live:** connect to `https://mcp.hoze.studio/mcp` (no install). Or run it locally, see [Run it](#run-it).

<img src="https://blockout-lowpoly.web.app/scenes/street.png" alt="Main Street at golden hour, built from blockout assets" width="720">

<sub>Every scene here is built from the free CC0 library. Ready to drop into Blender, Unity, Unreal or three.js.</sub>

</div>

---

## Why it matters

An agent that needs a chair, a tree or a whole street usually builds it from scratch: many tool calls, a lot of output tokens, and minutes of waiting. Each result looks different, so the scene does not match.

**blockout-mcp lets the agent fetch a checked model instead.** One search, one URL, one download. Every model is:

- in **real-world meters**, origin at the floor center, facing -Y
- under **500 faces**, one consistent style
- **CC0**: no attribution, no license checks

## What the library has

| | |
|---|---|
| Assets | **2,534** GLB models |
| Ready-made scenes | **30** (street, harbor, farm, park, living room, kitchen...) |
| Families | **124** (chair, booth, boardwalk, wagon, fridge, tree...) |
| Kits | **30** (diner, western, hospital, supermarket, garden...) |

## Scenes

| | | |
|---|---|---|
| <img src="https://blockout-lowpoly.web.app/scenes/harbor.png" width="240"><br>**Little harbor** | <img src="https://blockout-lowpoly.web.app/scenes/forest_camp.png" width="240"><br>**Campfire night** | <img src="https://blockout-lowpoly.web.app/scenes/living_room.png" width="240"><br>**Sunday living room** |
| <img src="https://blockout-lowpoly.web.app/scenes/farm.png" width="240"><br>**Family farm** | <img src="https://blockout-lowpoly.web.app/scenes/park.png" width="240"><br>**City park** | <img src="https://blockout-lowpoly.web.app/scenes/kitchen.png" width="240"><br>**Home kitchen** |

## An example call

Ask for a chair:

```json
{"tool": "blockout_search_assets", "arguments": {"query": "cafe chair", "limit": 1}}
```

Get back a size and a download link:

```json
{
  "id": "chair_cafe",
  "name": "Café chair",
  "family": "chair",
  "dims_m": [0.4, 0.478, 0.869],
  "faces": 86,
  "glb_url": "https://blockout-lowpoly.web.app/assets/chair_cafe.glb",
  "thumb_url": "https://blockout-lowpoly.web.app/assets/thumbs/chair_cafe.webp"
}
```

<img src="https://blockout-lowpoly.web.app/assets/thumbs/chair_cafe.webp" alt="Café chair" width="160">

The agent downloads `glb_url` with one `curl`. The file needs no checking.

## Tools

| Tool | What it does |
|---|---|
| `blockout_search_assets` | Find assets by words, family and height |
| `blockout_get_asset` | Size, faces, params and GLB URL for one asset |
| `blockout_list_families` | Families and how many assets each has |
| `blockout_list_scenes` | Ready-made scenes with cover images |
| `blockout_get_scene` | One scene: its GLB and the assets it uses |

## Connect

**Hosted (recommended):** `https://mcp.hoze.studio/mcp`

Add it to Claude Code:

```powershell
claude mcp add --transport http blockout https://mcp.hoze.studio/mcp
```

## Run it locally

```powershell
pip install -r requirements.txt
python blockout_mcp.py 8792
```

MCP endpoint: `http://127.0.0.1:8792/mcp`

```powershell
claude mcp add --transport http blockout http://127.0.0.1:8792/mcp
```

Set `BLOCKOUT_SITE` to point at another asset host. Set `BLOCKOUT_HOST` (default `127.0.0.1`) and `PORT` for server hosting; the included `Dockerfile` uses `0.0.0.0:8792`.

## Links

- Library and scenes: [blockout-lowpoly.web.app](https://blockout-lowpoly.web.app)
- Custom domain: [poly.hoze.studio](https://poly.hoze.studio)

## License

- **Assets:** CC0 1.0 (public domain). Free for any use, including commercial.
- **Server code:** see [LICENSE](LICENSE). Free for personal, educational and non-commercial use, and for businesses under USD 250,000 annual revenue. Larger businesses need a commercial license.
- Versions released before this change stay under MIT.
