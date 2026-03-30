from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.Enterprise
import github.GithubObject
import github.NamedUser
import github.Organization
from github.GithubObject import Attribute, CompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.Enterprise import Enterprise
    from github.NamedUser import NamedUser
    from github.Organization import Organization

class GithubApp(CompletableGithubObject):
    """
    This class represents GitHub apps.

    The reference can be found here
    https://docs.github.com/en/rest/reference/apps

    The OpenAPI schema can be found at

    - /components/schemas/integration
    - /components/schemas/nullable-integration

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'url': self._url.value})

    @property
    def client_id(self) -> str:
        pass

    @property
    def client_secret(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    def events(self) -> list[str]:
        pass

    @property
    def external_url(self) -> str:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def installations_count(self) -> int:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def owner(self) -> NamedUser | Organization | Enterprise:
        pass

    @property
    def pem(self) -> str:
        pass

    @property
    def permissions(self) -> dict[str, str]:
        pass

    @property
    def slug(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def webhook_secret(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass