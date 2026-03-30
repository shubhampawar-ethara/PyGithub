from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class Permissions(NonCompletableGithubObject):
    """
    This class represents Permissions.

    The OpenAPI schema can be found at

    - /components/schemas/collaborator/properties/permissions
    - /components/schemas/full-repository/properties/permissions
    - /components/schemas/minimal-repository/properties/permissions
    - /components/schemas/nullable-repository/properties/permissions
    - /components/schemas/repo-search-result-item/properties/permissions
    - /components/schemas/repository/properties/permissions
    - /components/schemas/team-repository/properties/permissions
    - /components/schemas/team/properties/permissions

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'admin': self._admin.value, 'maintain': self._maintain.value, 'pull': self._pull.value, 'push': self._push.value, 'triage': self._triage.value})

    @property
    def admin(self) -> bool:
        pass

    @property
    def maintain(self) -> bool:
        pass

    @property
    def pull(self) -> bool:
        pass

    @property
    def push(self) -> bool:
        pass

    @property
    def triage(self) -> bool:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass