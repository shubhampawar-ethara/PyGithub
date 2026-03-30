from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, CompletableGithubObject, NonCompletableGithubObject, NotSet

class Check(NonCompletableGithubObject):
    """
    This class represents Check.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#get-status-checks-protection

    The OpenAPI schema can be found at

    - /components/schemas/protected-branch-required-status-check/properties/checks/items
    - /components/schemas/status-check-policy/properties/checks/items

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'app_id': self._app_id.value, 'context': self._context.value})

    @property
    def app_id(self) -> int:
        pass

    @property
    def context(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass

class RequiredStatusChecks(CompletableGithubObject):
    """
    This class represents Required Status Checks.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#get-status-checks-protection

    The OpenAPI schema can be found at

    - /components/schemas/protected-branch-required-status-check
    - /components/schemas/status-check-policy

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'strict': self._strict.value, 'url': self._url.value})

    @property
    def checks(self) -> list[Check]:
        pass

    @property
    def contexts(self) -> list[str]:
        pass

    @property
    def contexts_url(self) -> str:
        pass

    @property
    def enforcement_level(self) -> str:
        pass

    @property
    def strict(self) -> bool:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass