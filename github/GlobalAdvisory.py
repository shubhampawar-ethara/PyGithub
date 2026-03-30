from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.AdvisoryBase
import github.AdvisoryCreditDetailed
import github.AdvisoryVulnerability
from github.AdvisoryBase import AdvisoryBase
from github.GithubObject import Attribute, NotSet
if TYPE_CHECKING:
    from github.AdvisoryCreditDetailed import AdvisoryCreditDetailed
    from github.AdvisoryVulnerability import AdvisoryVulnerability

class GlobalAdvisory(AdvisoryBase):
    """
    This class represents a GlobalAdvisory.

    https://docs.github.com/en/rest/security-advisories/global-advisories

    The OpenAPI schema can be found at

    - /components/schemas/global-advisory

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'ghsa_id': self.ghsa_id, 'summary': self.summary})

    @property
    def credits(self) -> list[AdvisoryCreditDetailed]:
        pass

    @property
    def epss(self) -> dict[str, Any]:
        pass

    @property
    def github_reviewed_at(self) -> datetime:
        pass

    @property
    def nvd_published_at(self) -> datetime:
        pass

    @property
    def references(self) -> list[str]:
        pass

    @property
    def repository_advisory_url(self) -> str:
        pass

    @property
    def source_code_location(self) -> str:
        pass

    @property
    def type(self) -> str:
        pass

    @property
    def vulnerabilities(self) -> list[AdvisoryVulnerability]:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass