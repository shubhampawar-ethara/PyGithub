from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.GithubObject
import github.NamedUser
import github.Organization
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.NamedUser import NamedUser
    from github.Organization import Organization

class CommitStatus(NonCompletableGithubObject):
    """
    This class represents CommitStatuses.The reference can be found here https://docs.github.com/en/rest/reference/repos#statuses

    The OpenAPI schema can be found at

    - /components/schemas/simple-commit-status
    - /components/schemas/status

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'state': self._state.value, 'context': self._context.value})

    @property
    def avatar_url(self) -> str:
        pass

    @property
    def context(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def creator(self) -> NamedUser | Organization:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def required(self) -> bool:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def target_url(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass