from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class CodeScanTool(NonCompletableGithubObject):
    """
    This class represents code scanning tools.

    The reference can be found here
    https://docs.github.com/en/rest/reference/code-scanning.

    The OpenAPI schema can be found at

    - /components/schemas/code-scanning-analysis-tool

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'guid': self.guid, 'name': self.name, 'version': self.version})

    @property
    def guid(self) -> str:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def version(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass