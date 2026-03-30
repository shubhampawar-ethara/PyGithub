from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class SecurityAndAnalysisFeature(NonCompletableGithubObject):
    """
    This class represents a Security and Analysis feature status.

    The OpenAPI schema can be found at

    - /components/schemas/security-and-analysis/properties/advanced_security
    - /components/schemas/security-and-analysis/properties/dependabot_security_updates
    - /components/schemas/security-and-analysis/properties/secret_scanning
    - /components/schemas/security-and-analysis/properties/secret_scanning_non_provider_patterns
    - /components/schemas/security-and-analysis/properties/secret_scanning_push_protection

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'status': self._status.value})

    @property
    def status(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass