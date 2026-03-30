from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
from typing_extensions import deprecated
import github.CheckRunAnnotation
import github.CheckRunOutput
import github.CheckSuite
import github.Deployment
import github.GithubApp
import github.GithubObject
import github.PullRequest
from github.GithubObject import Attribute, CompletableGithubObject, NotSet, Opt, is_defined, is_optional, is_optional_list
from github.PaginatedList import PaginatedList
if TYPE_CHECKING:
    from github.CheckRunAnnotation import CheckRunAnnotation
    from github.CheckRunOutput import CheckRunOutput
    from github.CheckSuite import CheckSuite
    from github.Deployment import Deployment
    from github.GithubApp import GithubApp
    from github.PullRequest import PullRequest

class CheckRun(CompletableGithubObject):
    """
    This class represents check runs.

    The reference can be found here
    https://docs.github.com/en/rest/reference/checks#check-runs

    The OpenAPI schema can be found at

    - /components/schemas/check-run

    .. warning::

        As of Feb 2025 according to GitHub Support
        "The Checks API does not support Fine-Grained PATs or classic PATs,
        only GitHub Apps can use the Checks API". Because of this you may see
        empty ``.output.*`` attributes. See
        https://github.com/PyGithub/PyGithub/issues/3227

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'conclusion': self._conclusion.value})

    @property
    def app(self) -> GithubApp:
        pass

    @property
    def check_suite(self) -> CheckSuite:
        pass

    @property
    @deprecated('Use property check_suite.id instead')
    def check_suite_id(self) -> int:
        pass

    @property
    def completed_at(self) -> datetime | None:
        pass

    @property
    def conclusion(self) -> str:
        pass

    @property
    def deployment(self) -> Deployment:
        pass

    @property
    def details_url(self) -> str:
        pass

    @property
    def external_id(self) -> str:
        pass

    @property
    def head_sha(self) -> str:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def output(self) -> CheckRunOutput:
        pass

    @property
    def pull_requests(self) -> list[PullRequest]:
        pass

    @property
    def started_at(self) -> datetime:
        pass

    @property
    def status(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    def get_annotations(self) -> PaginatedList[CheckRunAnnotation]:
        """
        :calls: `GET /repos/{owner}/{repo}/check-runs/{check_run_id}/annotations <https://docs.github.com/en/rest/reference/checks#list-check-run-annotations>`_
        """
        pass

    def edit(self, name: Opt[str]=NotSet, head_sha: Opt[str]=NotSet, details_url: Opt[str]=NotSet, external_id: Opt[str]=NotSet, status: Opt[str]=NotSet, started_at: Opt[datetime]=NotSet, conclusion: Opt[str]=NotSet, completed_at: Opt[datetime]=NotSet, output: Opt[dict]=NotSet, actions: Opt[list[dict]]=NotSet) -> None:
        """
        :calls: `PATCH /repos/{owner}/{repo}/check-runs/{check_run_id} <https://docs.github.com/en/rest/reference/checks#update-a-check-run>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass