from __future__ import annotations
from typing import Any
import github.NamedUser
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class AdvisoryCreditDetailed(NonCompletableGithubObject):
    """
    This class represents a credit that is assigned to a SecurityAdvisory.

    The reference can be found here
    https://docs.github.com/en/rest/security-advisories/repository-advisories

    The OpenAPI schema can be found at

    - /components/schemas/global-advisory/properties/credits/items
    - /components/schemas/repository-advisory-credit

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'user': self.user, 'type': self.type})

    @property
    def state(self) -> str:
        """
        :type: string
        """
        pass

    @property
    def type(self) -> str:
        """
        :type: string
        """
        pass

    @property
    def user(self) -> github.NamedUser.NamedUser:
        """
        :type: :class:`github.NamedUser.NamedUser`
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass