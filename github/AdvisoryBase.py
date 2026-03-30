from __future__ import annotations
from datetime import datetime
from typing import Any
from github.CVSS import CVSS
from github.CWE import CWE
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class AdvisoryBase(NonCompletableGithubObject):
    """
    This class represents the shared attributes between GlobalAdvisory, RepositoryAdvisory and DependabotAdvisory
    https://docs.github.com/en/rest/security-advisories/global-advisories
    https://docs.github.com/en/rest/security-advisories/repository-advisories
    https://docs.github.com/en/rest/dependabot/alerts
    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'ghsa_id': self.ghsa_id, 'summary': self.summary})

    @property
    def cve_id(self) -> str:
        pass

    @property
    def cvss(self) -> CVSS:
        pass

    @property
    def cvss_severities(self) -> dict[str, Any]:
        pass

    @property
    def cwes(self) -> list[CWE]:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    def ghsa_id(self) -> str:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def identifiers(self) -> list[dict]:
        pass

    @property
    def published_at(self) -> datetime:
        pass

    @property
    def severity(self) -> str:
        pass

    @property
    def summary(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def withdrawn_at(self) -> datetime:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass