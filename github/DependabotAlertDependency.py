from __future__ import annotations
from typing import Any
from github.AdvisoryVulnerabilityPackage import AdvisoryVulnerabilityPackage
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class DependabotAlertDependency(NonCompletableGithubObject):
    """
    This class represents a DependabotAlertDependency.

    The reference can be found here
    https://docs.github.com/en/rest/dependabot/alerts

    The OpenAPI schema can be found at

    - /components/schemas/dependabot-alert/properties/dependency

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'package': self.package, 'manifest_path': self.manifest_path})

    @property
    def manifest_path(self) -> str:
        pass

    @property
    def package(self) -> AdvisoryVulnerabilityPackage:
        pass

    @property
    def relationship(self) -> str:
        pass

    @property
    def scope(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass