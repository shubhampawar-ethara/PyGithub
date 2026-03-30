from __future__ import annotations
import urllib.parse
from datetime import datetime
from typing import Any
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class Secret(CompletableGithubObject):
    """
    This class represents a GitHub secret.

    The reference can be found here
    https://docs.github.com/en/rest/actions/secrets

    The OpenAPI schema can be found at

    - /components/schemas/actions-secret

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'name': self.name})

    @property
    def created_at(self) -> datetime:
        """
        :type: datetime.datetime
        """
        pass

    @property
    def name(self) -> str:
        """
        :type: string
        """
        pass

    @property
    def secrets_url(self) -> str:
        """
        :type: string
        """
        pass

    @property
    def updated_at(self) -> datetime:
        """
        :type: datetime.datetime
        """
        pass

    @property
    def url(self) -> str:
        """
        :type: string
        """
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/actions/secrets/{secret_name} <https://docs.github.com/rest/dependabot/secrets#delete-a-repository-secret>`_
        :calls: `DELETE /repos/{owner}/{repo}/dependabot/secrets/{secret_name} <https://docs.github.com/rest/dependabot/secrets#delete-a-repository-secret>`_
        :calls: `DELETE /repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name} <https://docs.github.com/en/rest/actions/secrets>`_
        :calls: `DELETE /orgs/{org}/actions/secrets/{secret_name} <https://docs.github.com/rest/actions/secrets#delete-an-organization-secret>`_
        :calls: `DELETE /orgs/{org}/dependabot/secrets/{secret_name} <https://docs.github.com/rest/dependabot/secrets#get-an-organization-secret>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass