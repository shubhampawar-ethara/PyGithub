from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NotSet
from github.Repository import Repository
from github.SecretScanAlert import SecretScanAlert

class OrganizationSecretScanAlert(SecretScanAlert):
    """
    This class represents a Secret Scanning Alert on an organization.

    The reference can be found here
    https://docs.github.com/en/rest/secret-scanning/secret-scanning#list-secret-scanning-alerts-for-an-organization

    The OpenAPI schema can be found at

    - /components/schemas/organization-secret-scanning-alert

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def repository(self) -> Repository:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass