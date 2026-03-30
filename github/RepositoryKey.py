from __future__ import annotations
from datetime import datetime
from typing import Any
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class RepositoryKey(CompletableGithubObject):
    """
    This class represents RepositoryKeys.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#deploy-keys

    The OpenAPI schema can be found at

    - /components/schemas/deploy-key

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'title': self._title.value})

    @property
    def added_by(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def enabled(self) -> bool:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def key(self) -> str:
        pass

    @property
    def last_used(self) -> datetime:
        pass

    @property
    def read_only(self) -> bool:
        pass

    @property
    def title(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def verified(self) -> bool:
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/keys/{key_id} <https://docs.github.com/en/rest/reference/repos#deploy-keys>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass