from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.CodeScanAlertInstance
import github.CodeScanRule
import github.CodeScanTool
import github.GithubObject
import github.NamedUser
import github.Organization
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
from github.PaginatedList import PaginatedList
if TYPE_CHECKING:
    from github.CodeScanAlertInstance import CodeScanAlertInstance
    from github.CodeScanRule import CodeScanRule
    from github.CodeScanTool import CodeScanTool
    from github.NamedUser import NamedUser
    from github.Organization import Organization

class CodeScanAlert(NonCompletableGithubObject):
    """
    This class represents alerts from code scanning.

    The reference can be found here
    https://docs.github.com/en/rest/reference/code-scanning.

    The OpenAPI schema can be found at

    - /components/schemas/code-scanning-alert
    - /components/schemas/code-scanning-alert-items

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'number': self.number, 'id': self.rule.id})

    @property
    def assignees(self) -> list[NamedUser]:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def dismissal_approved_by(self) -> NamedUser | Organization:
        pass

    @property
    def dismissed_at(self) -> datetime | None:
        pass

    @property
    def dismissed_by(self) -> NamedUser | None:
        pass

    @property
    def dismissed_comment(self) -> str | None:
        pass

    @property
    def dismissed_reason(self) -> str | None:
        pass

    @property
    def fixed_at(self) -> datetime | None:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def instances_url(self) -> str:
        pass

    @property
    def most_recent_instance(self) -> CodeScanAlertInstance:
        pass

    @property
    def number(self) -> int:
        pass

    @property
    def rule(self) -> CodeScanRule:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def tool(self) -> CodeScanTool:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def get_instances(self) -> PaginatedList[CodeScanAlertInstance]:
        """
        :calls: `GET /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/instances <https://docs.github.com/en/rest/code-scanning/code-scanning#list-instances-of-a-code-scanning-alert>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass