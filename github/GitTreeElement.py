from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class GitTreeElement(NonCompletableGithubObject):
    """
    This class represents GitTreeElements.

    The OpenAPI schema can be found at

    - /components/schemas/git-tree/properties/tree/items

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'sha': self._sha.value, 'path': self._path.value})

    @property
    def mode(self) -> str:
        pass

    @property
    def path(self) -> str:
        pass

    @property
    def sha(self) -> str:
        pass

    @property
    def size(self) -> int:
        pass

    @property
    def type(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass