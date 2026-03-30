from __future__ import annotations
from typing import Any
from github.DependabotAlert import DependabotAlert
from github.GithubObject import Attribute, NotSet
from github.Repository import Repository

class OrganizationDependabotAlert(DependabotAlert):
    """
    This class represents a Dependabot alert on an organization.

    The reference can be found here
    https://docs.github.com/en/rest/dependabot/alerts#list-dependabot-alerts-for-an-organization

    The OpenAPI schema can be found at

    - /components/schemas/dependabot-alert-with-repository

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def repository(self) -> Repository:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass