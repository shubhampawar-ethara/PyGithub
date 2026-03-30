from __future__ import annotations
from typing import Any
from github.CodeScanAlert import CodeScanAlert
from github.GithubObject import Attribute, NotSet
from github.Repository import Repository

class OrganizationCodeScanAlert(CodeScanAlert):
    """
    This class represents a Code Scan Alerts for an organization.

    The reference can be found here
    https://docs.github.com/en/rest/code-scanning/code-scanning#list-code-scanning-alerts-for-an-organization

    The OpenAPI schema can be found at

    - /components/schemas/code-scanning-organization-alert-items

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def repository(self) -> Repository:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass