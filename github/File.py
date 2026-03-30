from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class File(NonCompletableGithubObject):
    """
    This class represents Files.

    The OpenAPI schema can be found at

    - /components/schemas/diff-entry

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'sha': self._sha.value, 'filename': self._filename.value})

    @property
    def additions(self) -> int:
        pass

    @property
    def blob_url(self) -> str:
        pass

    @property
    def changes(self) -> int:
        pass

    @property
    def contents_url(self) -> str:
        pass

    @property
    def deletions(self) -> int:
        pass

    @property
    def filename(self) -> str:
        pass

    @property
    def patch(self) -> str:
        pass

    @property
    def previous_filename(self) -> str:
        pass

    @property
    def raw_url(self) -> str:
        pass

    @property
    def sha(self) -> str:
        pass

    @property
    def status(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass