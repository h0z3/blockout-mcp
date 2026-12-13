# blockout-mcp

A read-only [MCP](https://modelcontextprotocol.io) server for the **blockout** library: free, CC0 low-poly 3D assets (GLB, meters, under 500 faces) that AI agents can search and download.

Tools:
- `blockout_search_assets`: find assets by words, family, and height.
- `blockout_get_asset`: size, faces, params and the GLB URL for one asset.
- `blockout_list_families`: families and how many assets each has.
- `blockout_list_scenes` / `blockout_get_scene`: ready-made scenes as one GLB.

The models are served from the public site, so this repo has no 3D files.

## Run

```powershell
pip install -r requirements.txt
python blockout_mcp.py 8792
```

MCP endpoint: `http://127.0.0.1:8792/mcp`

Add it to Claude Code:

```powershell
claude mcp add --transport http blockout http://127.0.0.1:8792/mcp
```

Set `BLOCKOUT_SITE` to use another asset host.

## Status

Hosted endpoint: coming soon. Until then, run it locally.

## License

Code: MIT. Assets: CC0 (no attribution required).
