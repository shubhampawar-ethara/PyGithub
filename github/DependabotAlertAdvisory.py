from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.DependabotAlertVulnerability
from github.AdvisoryBase import AdvisoryBase
from github.GithubObject import Attribute, NotSet
if TYPE_CHECKING:
    from github.DependabotAlertVulnerability import DependabotAlertVulnerability

class DependabotAlertAdvisory(AdvisoryBase):
    """
    This class represents a package flagged by a Dependabot alert that is vulnerable to a parent SecurityAdvisory.

    The reference can be found here
    https://docs.github.com/en/rest/dependabot/alerts

    The OpenAPI schema can be found at

    - /components/schemas/dependabot-alert-security-advisory

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def references(self) -> list[dict]:
        pass

    @property
    def vulnerabilities(self) -> list[DependabotAlertVulnerability]:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass