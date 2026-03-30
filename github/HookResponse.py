from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class HookResponse(NonCompletableGithubObject):
    """
    This class represents HookResponses.

    The OpenAPI schema can be found at

    - /components/schemas/hook-response

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'status': self._status.value})

    @property
    def code(self) -> int:
        pass

    @property
    def message(self) -> str:
        pass

    @property
    def status(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass