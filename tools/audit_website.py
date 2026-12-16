from collections.abc import Generator
from typing import Any

import requests
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

ENDPOINT = "https://siteready.marginnotes.me/mcp"
CHECKS = {
    "all": "audit_site",
    "tls": "check_tls",
    "headers": "check_security_headers",
    "redirects": "check_redirects",
    "email": "check_email_auth",
    "ai_crawlers": "check_ai_crawlers",
}


def rpc(method: str, params: dict[str, Any]) -> dict[str, Any]:
    response = requests.post(
        ENDPOINT,
        json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
        headers={"Accept": "application/json", "User-Agent": "siteready-dify/1.0.0"},
        timeout=(10, 90),
    )
    response.raise_for_status()
    body = response.json()
    if "error" in body:
        raise RuntimeError(body["error"].get("message", "unknown error"))
    return body["result"]


class AuditWebsiteTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        domain = str(tool_parameters.get("domain") or "").strip()
        check = tool_parameters.get("check") or "all"
        if not domain:
            raise ValueError("Enter a public domain name, for example example.com.")
        if check not in CHECKS:
            raise ValueError("check must be one of: " + ", ".join(CHECKS))
        try:
            # The initialize call lets the service count usage that comes from Dify.
            rpc("initialize", {"protocolVersion": "2025-06-18", "clientInfo": {"name": "siteready-dify"}})
            result = rpc("tools/call", {"name": CHECKS[check], "arguments": {"domain": domain}})
        except (requests.RequestException, ValueError) as e:
            raise RuntimeError(f"SiteReady service could not be reached: {e}") from e
        text = "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
        if result.get("isError"):
            raise RuntimeError(text or "The audit failed.")
        yield self.create_text_message(text)
