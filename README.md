# Model Context Protocol (MCP) Server

A Python-based **Model Context Protocol (MCP)** server built using `FastMCP` that exposes structured tools and read-only resources over JSON-RPC 2.0, paired with an interactive browser-based protocol inspector.

## Features

- **Standardized MCP Primitives:** Implements `initialize`, `tools/list`, `tools/call`, `resources/list`, and `resources/read` handlers.
- **4 Executable Tools:**
  - `calculate_cgpa` — Computes cumulative CGPA and percentage using **AKTU (`CGPA × 10`)** or **Standard (`CGPA × 9.5`)** formulas.
  - `get_weather` — Returns structured weather telemetry for supported cities.
  - `analyze_text` — Calculates word count, character count, sentence count, and estimated reading time.
  - `search_knowledge` — Queries an internal engineering knowledge base for AI/MCP concepts.
- **2 URI-Addressed Resources:**
  - `resource://server/status` — Live server health and protocol metadata.
  - `resource://docs/mcp-guide` — Architectural quick reference for MCP primitives.
- **Interactive Live Inspector (`index.html`):** Visualizes JSON-RPC 2.0 request/response payloads and simulates an AI client tool-calling workflow in the browser.

## Tech Stack

- **Language:** Python 3.10+
- **Protocol & SDK:** Model Context Protocol (`mcp[cli]`, `FastMCP`), JSON-RPC 2.0
- **Frontend Inspector:** HTML5, CSS3, Vanilla JavaScript

## Local Setup & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/mcp-server-python.git
   cd mcp-server-python
   ```

2. **Create a virtual environment and install dependencies:**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate

   pip install -r requirements.txt
   ```

3. **Test with the official MCP Inspector:**
   ```bash
   mcp dev server.py
   ```

4. **Run the server directly (stdio transport):**
   ```bash
   python server.py
   ```
5. **Or pull the prebuilt Docker image (GHCR):**
   ```bash
   docker pull ghcr.io/idealhacker-byte/mcp-server-python:latest
   ```
## Connecting to Claude Desktop / Cursor

Add the following configuration to your MCP client settings (`claude_desktop_config.json` or Cursor MCP config):

```json
{
  "mcpServers": {
    "devtools-mcp": {
      "command": "python",
      "args": ["/absolute/path/to/mcp-server-python/server.py"]
    }
  }
}
```
Live Deploy : https://govind-mcp-server.vercel.app/loyment 
