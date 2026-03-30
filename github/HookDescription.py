from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class HookDescription(NonCompletableGithubObject):
    """
    This class represents HookDescriptions.
    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'name': self._name.value})

    @property
    def events(self) -> list[str]:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def schema(self) -> list[list[str]]:
        pass

    @property
    def supported_events(self) -> list[str]:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass