from __future__ import annotations
import urllib.parse
from datetime import datetime
from typing import Any
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class Variable(CompletableGithubObject):
    """
    This class represents a GitHub variable.

    The reference can be found here
    https://docs.github.com/en/rest/actions/variables

    The OpenAPI schema can be found at

    - /components/schemas/actions-variable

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

    @property
    def value(self) -> str:
        """
        :type: string
        """
        pass

    @property
    def variables_url(self) -> str:
        """
        :type: string
        """
        pass

    def edit(self, value: str) -> bool:
        """
        :calls: `PATCH /repos/{owner}/{repo}/actions/variables/{name} <https://docs.github.com/en/rest/reference/actions/variables#update-a-repository-variable>`_
        :param variable_name: string
        :param value: string
        :rtype: bool
        """
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /orgs/{org}/actions/variables/{name} <https://docs.github.com/rest/actions/variables#delete-an-organization-variable>`_
        :calls: `DELETE /repos/{owner}/{repo}/actions/variables/{name} <https://docs.github.com/rest/actions/variables#delete-a-repository-variable>`_
        :calls: `DELETE /repos/{owner}/{repo}/environments/{environment_name}/variables/{name} <https://docs.github.com/rest/actions/variables#delete-an-environment-variable>`_
        :rtype: None
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass