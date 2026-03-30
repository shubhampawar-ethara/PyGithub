from __future__ import annotations
from collections.abc import Iterable
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.AdvisoryCredit
import github.AdvisoryCreditDetailed
import github.AdvisoryVulnerability
import github.NamedUser
import github.Repository
import github.Team
from github.AdvisoryBase import AdvisoryBase
from github.GithubObject import Attribute, NotSet, Opt
if TYPE_CHECKING:
    from github.AdvisoryCredit import AdvisoryCredit, Credit
    from github.AdvisoryCreditDetailed import AdvisoryCreditDetailed
    from github.AdvisoryVulnerability import AdvisoryVulnerability, AdvisoryVulnerabilityInput
    from github.NamedUser import NamedUser
    from github.Repository import Repository
    from github.Team import Team

class RepositoryAdvisory(AdvisoryBase):
    """
    This class represents a RepositoryAdvisory.

    The reference can be found here
    https://docs.github.com/en/rest/security-advisories/repository-advisories

    The OpenAPI schema can be found at

    - /components/schemas/repository-advisory

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def author(self) -> NamedUser:
        pass

    @property
    def closed_at(self) -> datetime:
        pass

    @property
    def collaborating_teams(self) -> list[Team]:
        pass

    @property
    def collaborating_users(self) -> list[NamedUser]:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def credits(self) -> list[AdvisoryCredit]:
        pass

    @property
    def credits_detailed(self) -> list[AdvisoryCreditDetailed]:
        pass

    @property
    def cwe_ids(self) -> list[str]:
        pass

    @property
    def private_fork(self) -> Repository:
        pass

    @property
    def publisher(self) -> NamedUser:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def submission(self) -> dict[str, Any]:
        pass

    @property
    def vulnerabilities(self) -> list[AdvisoryVulnerability]:
        pass

    def add_vulnerability(self, ecosystem: str, package_name: str | None=None, vulnerable_version_range: str | None=None, patched_versions: str | None=None, vulnerable_functions: list[str] | None=None) -> None:
        """
        :calls: `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id} <https://docs.github.com/en/rest/security-advisories/repository-advisories>`        """
        pass

    def add_vulnerabilities(self, vulnerabilities: Iterable[AdvisoryVulnerabilityInput]) -> None:
        """
        :calls: `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id} <https://docs.github.com/en/rest/security-advisories/repository-advisories>`
        """
        pass

    def offer_credit(self, login_or_user: str | github.NamedUser.NamedUser, credit_type: str) -> None:
        """
        Offers credit to a user for a vulnerability in a repository.

        Unless you are giving credit to yourself, the user having credit offered will need to explicitly accept the credit.
        :calls: `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id} <https://docs.github.com/en/rest/security-advisories/repository-advisories>`

        """
        pass

    def offer_credits(self, credited: Iterable[Credit]) -> None:
        """
        Offers credit to a list of users for a vulnerability in a repository.

        Unless you are giving credit to yourself, the user having credit offered will need to explicitly accept the credit.
        :calls: `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id} <https://docs.github.com/en/rest/security-advisories/repository-advisories>`
        :param credited: iterable of dict with keys "login" and "type"

        """
        pass

    def revoke_credit(self, login_or_user: str | github.NamedUser.NamedUser) -> None:
        """
        :calls: `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id} <https://docs.github.com/en/rest/security-advisories/repository-advisories>`_
        """
        pass

    def clear_credits(self) -> None:
        """
        :calls: `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id} <https://docs.github.com/en/rest/security-advisories/repository-advisories>`_
        """
        pass

    def edit(self, summary: Opt[str]=NotSet, description: Opt[str]=NotSet, severity_or_cvss_vector_string: Opt[str]=NotSet, cve_id: Opt[str]=NotSet, vulnerabilities: Opt[Iterable[AdvisoryVulnerabilityInput]]=NotSet, cwe_ids: Opt[Iterable[str]]=NotSet, credits: Opt[Iterable[Credit]]=NotSet, state: Opt[str]=NotSet) -> RepositoryAdvisory:
        """
        :calls: `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id} <https://docs.github.com/en/rest/security-advisories/repository-advisories>`_
        """
        pass

    def accept_report(self) -> None:
        """
        Accepts the advisory reported from an external reporter via private vulnerability reporting.

        :calls: `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id} <https://docs.github.com/en/rest/security-advisories/repository-advisories>`

        """
        pass

    def publish(self) -> None:
        """
        Publishes the advisory.

        :calls: `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id} <https://docs.github.com/en/rest/security-advisories/repository-advisories>`

        """
        pass

    def request_cve(self) -> None:
        """
        Requests a CVE for the advisory.

        :calls: `POST /repos/{owner}/{repo}/security-advisories/{ghsa_id}/cve <https://docs.github.com/en/rest/security-advisories/repository-advisories#request-a-cve-for-a-repository-security-advisory>`_

        """
        pass

    def close(self) -> None:
        """
        Closes the advisory.

        :calls: `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id} <https://docs.github.com/en/rest/security-advisories/repository-advisories>`

        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass