from __future__ import annotations
from typing import Any, Union
from typing_extensions import TypedDict
import github.NamedUser
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class SimpleCredit(TypedDict):
    """
    A simple credit for a security advisory.
    """
    login: str | github.NamedUser.NamedUser
    type: str
Credit = Union[SimpleCredit, 'AdvisoryCredit']

class AdvisoryCredit(NonCompletableGithubObject):
    """
    This class represents a credit that is assigned to a SecurityAdvisory.

    The reference can be found here
    https://docs.github.com/en/rest/security-advisories/repository-advisories

    The OpenAPI schema can be found at

    - /components/schemas/repository-advisory/properties/credits/items

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'login': self.login, 'type': self.type})

    @property
    def login(self) -> str:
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

    @staticmethod
    def _validate_credit(credit: Credit) -> None:
        pass

    @staticmethod
    def _to_github_dict(credit: Credit) -> SimpleCredit:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass