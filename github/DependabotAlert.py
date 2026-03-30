from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.AdvisoryVulnerabilityPackage
import github.DependabotAlertAdvisory
import github.DependabotAlertDependency
import github.DependabotAlertVulnerability
import github.NamedUser
import github.Organization
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.DependabotAlertAdvisory import DependabotAlertAdvisory
    from github.DependabotAlertDependency import DependabotAlertDependency
    from github.DependabotAlertVulnerability import DependabotAlertVulnerability
    from github.NamedUser import NamedUser
    from github.Organization import Organization

class DependabotAlert(NonCompletableGithubObject):
    """
    This class represents a DependabotAlert.

    The reference can be found here
    https://docs.github.com/en/rest/dependabot/alerts

    The OpenAPI schema can be found at

    - /components/schemas/dependabot-alert

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'number': self.number, 'ghsa_id': self.security_advisory.ghsa_id})

    @property
    def auto_dismissed_at(self) -> datetime:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def dependency(self) -> DependabotAlertDependency:
        pass

    @property
    def dismissed_at(self) -> datetime | None:
        pass

    @property
    def dismissed_by(self) -> NamedUser | Organization | None:
        pass

    @property
    def dismissed_comment(self) -> str | None:
        pass

    @property
    def dismissed_reason(self) -> str | None:
        pass

    @property
    def fixed_at(self) -> str | None:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def number(self) -> int:
        pass

    @property
    def security_advisory(self) -> DependabotAlertAdvisory:
        pass

    @property
    def security_vulnerability(self) -> DependabotAlertVulnerability:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass