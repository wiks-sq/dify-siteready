from typing import Any

from dify_plugin import ToolProvider


class SitereadyProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        """The free service needs no credentials."""
