from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class GitObject(NonCompletableGithubObject):
    """
    This class represents GitObjects.

    The OpenAPI schema can be found at

    - /components/schemas/git-ref/properties/object
    - /components/schemas/git-tag/properties/object

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'sha': self._sha.value})

    @property
    def sha(self) -> str:
        pass

    @property
    def type(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass