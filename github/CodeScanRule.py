from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class CodeScanRule(NonCompletableGithubObject):
    """
    This class represents Alerts from code scanning.

    The reference can be found here
    https://docs.github.com/en/rest/reference/code-scanning.

    The OpenAPI schema can be found at

    - /components/schemas/code-scanning-alert-rule
    - /components/schemas/code-scanning-alert-rule-summary

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self.id, 'name': self.name})

    @property
    def description(self) -> str:
        pass

    @property
    def full_description(self) -> str:
        pass

    @property
    def help(self) -> str:
        pass

    @property
    def help_uri(self) -> str:
        pass

    @property
    def id(self) -> str:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def security_severity_level(self) -> str:
        pass

    @property
    def severity(self) -> str:
        pass

    @property
    def tags(self) -> list[str]:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass