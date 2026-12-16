from datetime import datetime
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP Server
mcp = FastMCP("DevTools-MCP-Server")


# ---------------------------------------------------------
# TOOLS (Model-controlled functions)
# ---------------------------------------------------------

@mcp.tool()
def get_weather(city: str) -> dict:
    """Get current weather conditions for a given city."""
    mock_db = {
        "delhi": {"temp_c": 24, "condition": "Hazy Sunshine", "humidity": "48%"},
        "greater noida": {"temp_c": 23, "condition": "Clear Sky", "humidity": "45%"},
        "tokyo": {"temp_c": 11, "condition": "Partly Cloudy", "humidity": "55%"},
        "bangalore": {"temp_c": 26, "condition": "Pleasant Breeze", "humidity": "60%"},
        "new york": {"temp_c": 6, "condition": "Crisp & Clear", "humidity": "40%"},
    }
    key = city.strip().lower()
    data = mock_db.get(
        key,
        {"temp_c": 22, "condition": "Clear", "humidity": "50%"},
    )
    return {"city": city, **data}


@mcp.tool()
def calculate_cgpa(sgpas: list[float], formula: str = "aktu") -> dict:
    """
    Calculate cumulative CGPA and equivalent percentage from semester SGPAs.
    Supports 'aktu' (CGPA * 10) and 'standard' (CGPA * 9.5) formulas.
    """
    if not sgpas:
        return {"error": "Provide at least one SGPA value."}

    cgpa = round(sum(sgpas) / len(sgpas), 2)
    selected_formula = formula.strip().lower()

    if selected_formula == "aktu":
        percentage = round(cgpa * 10, 2)
        formula_label = "CGPA × 10 (AKTU)"
    else:
        percentage = round(cgpa * 9.5, 2)
        formula_label = "CGPA × 9.5 (Standard / CBSE)"

    standing = (
        "First Class with Distinction"
        if cgpa >= 7.5
        else "First Class"
        if cgpa >= 6.0
        else "Second Class"
    )

    return {
        "semesters_counted": len(sgpas),
        "sgpas": sgpas,
        "cgpa": cgpa,
        "equivalent_percentage": f"{percentage}%",
        "formula": formula_label,
        "standing": standing,
    }


@mcp.tool()
def analyze_text(text: str) -> dict:
    """Analyze text metrics including word count, character count, and reading time."""
    words = [w for w in text.strip().split() if w]
    sentences = [s for s in text.split(".") if s.strip()]
    reading_time_sec = max(1, round((len(words) / 200) * 60))

    return {
        "word_count": len(words),
        "character_count": len(text),
        "sentence_count": len(sentences),
        "estimated_reading_time": f"{reading_time_sec} sec",
    }


@mcp.tool()
def search_knowledge(query: str) -> dict:
    """Search internal engineering knowledge base for AI/MCP topics."""
    kb = {
        "mcp": "Model Context Protocol (MCP) standardizes how AI clients connect to external tools and data sources over JSON-RPC 2.0.",
        "rag": "Retrieval-Augmented Generation combines vector/keyword search with LLM generation to ground responses in external documents.",
        "json-rpc": "JSON-RPC 2.0 is a lightweight stateless remote procedure call protocol used as the wire format in MCP.",
        "fastmcp": "FastMCP is the high-level Python framework in the official MCP SDK that turns type-hinted functions into MCP tools.",
    }
    q = query.strip().lower()
    matches = {k: v for k, v in kb.items() if k in q or q in v.lower()}

    return {
        "query": query,
        "matches_found": len(matches),
        "results": matches if matches else {"info": "No exact match found in local knowledge base."},
    }


# ---------------------------------------------------------
# RESOURCES (Application-controlled read-only context)
# ---------------------------------------------------------

@mcp.resource("resource://server/status")
def get_server_status() -> str:
    """Live runtime health and capability metadata for the MCP server."""
    return (
        f"Server: DevTools-MCP-Server\n"
        f"Protocol: MCP 2024-11-05 (JSON-RPC 2.0)\n"
        f"Status: Healthy\n"
        f"Timestamp: {datetime.now().isoformat()}\n"
        f"Active Tools: 4 | Active Resources: 2"
    )


@mcp.resource("resource://docs/mcp-guide")
def get_mcp_guide() -> str:
    """Quick architectural reference for Model Context Protocol primitives."""
    return (
        "# MCP Architecture Quick Guide\n"
        "- Tools: Executable functions invoked by the LLM (e.g., calculate_cgpa, get_weather).\n"
        "- Resources: Read-only URI-addressed data exposed to the client (e.g., resource://server/status).\n"
        "- Transport: stdio for local desktop clients, SSE/Streamable HTTP for remote deployments."
    )


if __name__ == "__main__":
    mcp.run()
