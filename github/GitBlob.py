from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class GitBlob(CompletableGithubObject):
    """
    This class represents GitBlobs.

    The reference can be found here
    https://docs.github.com/en/rest/reference/git#blobs

    The OpenAPI schema can be found at

    - /components/schemas/blob
    - /components/schemas/short-blob

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'sha': self._sha.value})

    @property
    def content(self) -> str:
        pass

    @property
    def encoding(self) -> str:
        pass

    @property
    def highlighted_content(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def sha(self) -> str:
        pass

    @property
    def size(self) -> int:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass