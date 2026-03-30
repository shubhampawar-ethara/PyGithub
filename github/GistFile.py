from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class GistFile(NonCompletableGithubObject):
    """
    This class represents GistFiles.

    The OpenAPI schema can be found at

    - /components/schemas/base-gist/properties/files
    - /components/schemas/gist-simple/properties/files
    - /components/schemas/gist-simple/properties/fork_of/properties/files

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'filename': self._filename.value})

    @property
    def content(self) -> str:
        pass

    @property
    def filename(self) -> str:
        pass

    @property
    def language(self) -> str:
        pass

    @property
    def raw_url(self) -> str:
        pass

    @property
    def size(self) -> int:
        pass

    @property
    def type(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass