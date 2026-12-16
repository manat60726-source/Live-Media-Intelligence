"""Local MCP discovery tools. No network fetching, capture, or media transfer."""
from mcp.server.fastmcp import FastMCP
from discover import resolve

mcp = FastMCP("Live Media Intelligence")

@mcp.tool()
def discover_video(query: str) -> dict:
    """Prepare public video search links or validate a supported video URL.
    Does not open, download, or analyze a video. Ask the user to review links
    before opening them through a trusted browser.
    """
    return {"preview": resolve(query), "opened": False,
            "media_transferred": False, "requires_user_review": True}

@mcp.tool()
def media_capabilities() -> dict:
    """Describe implemented capabilities and privacy boundaries."""
    return {"discovery": True, "automatic_playback": False,
            "remote_media_analysis": False, "provider_upload": False,
            "local_file_analysis": "Separate CLI or Studio",
            "network_access": False}

if __name__ == "__main__":
    mcp.run(transport="stdio")
