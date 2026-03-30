from __future__ import annotations
from typing import Any
import github.SecurityAndAnalysisFeature
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class SecurityAndAnalysis(NonCompletableGithubObject):
    """
    This class represents Security and Analysis Settings.

    The OpenAPI schema can be found at

    - /components/schemas/security-and-analysis

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        repr_attributes = {'advanced_security': repr(self._advanced_security.value), 'dependabot_security_updates': repr(self._dependabot_security_updates.value), 'secret_scanning': repr(self._secret_scanning.value), 'secret_scanning_non_provider_patterns': repr(self._secret_scanning_non_provider_patterns.value), 'secret_scanning_push_protection': repr(self._secret_scanning_push_protection.value), 'secret_scanning_validity_checks': repr(self._secret_scanning_validity_checks.value)}
        return self.get__repr__(repr_attributes)

    @property
    def advanced_security(self) -> github.SecurityAndAnalysisFeature.SecurityAndAnalysisFeature:
        pass

    @property
    def dependabot_security_updates(self) -> github.SecurityAndAnalysisFeature.SecurityAndAnalysisFeature:
        pass

    @property
    def secret_scanning(self) -> github.SecurityAndAnalysisFeature.SecurityAndAnalysisFeature:
        pass

    @property
    def secret_scanning_ai_detection(self) -> str:
        pass

    @property
    def secret_scanning_non_provider_patterns(self) -> github.SecurityAndAnalysisFeature.SecurityAndAnalysisFeature:
        pass

    @property
    def secret_scanning_push_protection(self) -> github.SecurityAndAnalysisFeature.SecurityAndAnalysisFeature:
        pass

    @property
    def secret_scanning_validity_checks(self) -> github.SecurityAndAnalysisFeature.SecurityAndAnalysisFeature:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass