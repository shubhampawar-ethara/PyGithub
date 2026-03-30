from __future__ import annotations
from datetime import datetime
from typing import Any
import github.GithubObject
import github.NamedUser
import github.Organization
import github.Repository
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class Event(NonCompletableGithubObject):
    """
    This class represents Events.

    The reference can be found here
    https://docs.github.com/en/rest/reference/activity#events

    The OpenAPI schema can be found at

    - /components/schemas/event

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'type': self._type.value})

    @property
    def actor(self) -> github.NamedUser.NamedUser:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def id(self) -> str:
        pass

    @property
    def org(self) -> github.Organization.Organization:
        pass

    @property
    def payload(self) -> dict[str, Any]:
        pass

    @property
    def public(self) -> bool:
        pass

    @property
    def repo(self) -> github.Repository.Repository:
        pass

    @property
    def type(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass