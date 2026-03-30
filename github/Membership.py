from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.NamedUser
import github.Organization
from github.GithubObject import Attribute, CompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.NamedUser import NamedUser
    from github.Organization import Organization

class Membership(CompletableGithubObject):
    """
    This class represents Membership of an organization.

    The reference can be found here
    https://docs.github.com/en/rest/reference/orgs

    The OpenAPI schema can be found at

    - /components/schemas/org-membership
    - /components/schemas/team-membership

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'url': self._url.value})

    @property
    def direct_membership(self) -> bool:
        pass

    @property
    def enterprise_teams_providing_indirect_membership(self) -> list[str]:
        pass

    @property
    def organization(self) -> Organization:
        pass

    @property
    def organization_url(self) -> str:
        pass

    @property
    def permissions(self) -> dict[str, Any]:
        pass

    @property
    def role(self) -> str:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def user(self) -> NamedUser:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass