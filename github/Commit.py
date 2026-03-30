from __future__ import annotations
import urllib.parse
from typing import TYPE_CHECKING, Any
import github.Branch
import github.CheckRun
import github.CheckSuite
import github.CommitCombinedStatus
import github.CommitComment
import github.CommitStats
import github.CommitStatus
import github.File
import github.GitCommit
import github.NamedUser
import github.PaginatedList
import github.Repository
from github.GithubObject import Attribute, CompletableGithubObjectWithPaginatedProperty, NotSet, Opt, is_optional
from github.PaginatedList import PaginatedList
if TYPE_CHECKING:
    from github.Branch import Branch
    from github.CheckRun import CheckRun
    from github.CheckSuite import CheckSuite
    from github.CommitCombinedStatus import CommitCombinedStatus
    from github.CommitComment import CommitComment
    from github.CommitStats import CommitStats
    from github.CommitStatus import CommitStatus
    from github.File import File
    from github.GitCommit import GitCommit
    from github.NamedUser import NamedUser
    from github.PullRequest import PullRequest
    from github.Repository import Repository

class Commit(CompletableGithubObjectWithPaginatedProperty):
    """
    This class represents Commits.

    The reference can be found here
    https://docs.github.com/en/rest/commits/commits#get-a-commit

    This class has a `paginated property <https://pygithub.readthedocs.io/en/stable/utilities.html#classes-with-paginated-properties>`_.
    For details, see :meth:`Commit.files` or :meth:`Commit.get_files`.

    The OpenAPI schema can be found at

    - /components/schemas/branch-short/properties/commit
    - /components/schemas/commit
    - /components/schemas/commit-search-result-item/properties/parents/items
    - /components/schemas/commit/properties/parents/items
    - /components/schemas/short-branch/properties/commit
    - /components/schemas/tag/properties/commit

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'sha': self._sha.value})

    @property
    def _identity(self) -> str:
        pass

    @property
    def author(self) -> NamedUser:
        pass

    @property
    def comments_url(self) -> str:
        pass

    @property
    def commit(self) -> GitCommit:
        pass

    @property
    def committer(self) -> NamedUser:
        pass

    @property
    def files(self) -> PaginatedList[File]:
        """
        This is a `paginated property <https://pygithub.readthedocs.io/en/stable/utilities.html#classes-with-paginated-properties>`_.

        Iterating over this paginated list may fetch multiple pages. The size of these pages can be controlled via
        the ``…_per_page`` parameter of :meth:`github.Repository.Repository.get_commit`,
        :meth:`github.Commit.Commit.get_files`, or :meth:`github.Github`.

        If no ``per_page`` is given, the default page size is 300. The maximum is 300.

        At most 3000 files can be retrieved.
        """
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def parents(self) -> list[Commit]:
        pass

    @property
    def repository(self) -> Repository:
        pass

    @property
    def sha(self) -> str:
        pass

    @property
    def stats(self) -> CommitStats:
        pass

    @property
    def text_matches(self) -> dict[str, Any]:
        pass

    def create_comment(self, body: str, line: Opt[int]=NotSet, path: Opt[str]=NotSet, position: Opt[int]=NotSet) -> CommitComment:
        """
        :calls: `POST /repos/{owner}/{repo}/commits/{commit_sha}/comments <https://docs.github.com/en/rest/reference/repos#comments>`_
        """
        pass

    def create_status(self, state: str, target_url: Opt[str]=NotSet, description: Opt[str]=NotSet, context: Opt[str]=NotSet) -> CommitStatus:
        """
        :calls: `POST /repos/{owner}/{repo}/statuses/{sha} <https://docs.github.com/en/rest/reference/repos#statuses>`_
        """
        pass

    def get_branches_where_head(self) -> list[Branch]:
        """
        :calls: `GET /repos/{owner}/{repo}/commits/{commit_sha}/branches-where-head <https://docs.github.com/rest/commits/commits#list-branches-for-head-commit>`_
        """
        pass

    def get_comments(self) -> PaginatedList[CommitComment]:
        """
        :calls: `GET /repos/{owner}/{repo}/commits/{commit_sha}/comments <https://docs.github.com/en/rest/reference/repos#comments>`_
        """
        pass

    def get_files(self, *, commit_files_per_page: int | None=None) -> PaginatedList[File]:
        """
        :calls: `GET /repos/{owner}/{repo}/commits/{sha} <https://docs.github.com/en/rest/reference/repos#commits>`_

        Identical to calling :meth:`github.Commit.Commit.files`, except that this uses the given ``per_page`` value.

        For more details, see :meth:`github.Commit.Commit.files`.

        :param commit_files_per_page: int Number of files retrieved per page.
               Iterating over the files will fetch pages of this size. The default page size is 300, the maximum is 300.
               At most 3000 files can be retrieved.
        """
        pass

    def get_statuses(self) -> PaginatedList[CommitStatus]:
        """
        :calls: `GET /repos/{owner}/{repo}/statuses/{sha} <https://docs.github.com/en/rest/reference/repos#statuses>`_
        """
        pass

    def get_combined_status(self) -> CommitCombinedStatus:
        """
        :calls: `GET /repos/{owner}/{repo}/commits/{ref}/status <http://docs.github.com/en/rest/reference/repos#statuses>`_
        """
        pass

    def get_pulls(self) -> PaginatedList[PullRequest]:
        """
        :calls: `GET /repos/{owner}/{repo}/commits/{commit_sha}/pulls <https://docs.github.com/en/rest/reference/repos#list-pull-requests-associated-with-a-commit>`_
        """
        pass

    def get_check_runs(self, check_name: Opt[str]=NotSet, status: Opt[str]=NotSet, filter: Opt[str]=NotSet) -> PaginatedList[CheckRun]:
        """
        :calls: `GET /repos/{owner}/{repo}/commits/{ref}/check-runs <https://docs.github.com/en/rest/reference/checks#list-check-runs-for-a-git-reference>`_
        """
        pass

    def get_check_suites(self, app_id: Opt[int]=NotSet, check_name: Opt[str]=NotSet) -> PaginatedList[CheckSuite]:
        """
        :class: `GET /repos/{owner}/{repo}/commits/{ref}/check-suites <https://docs.github.com/en/rest/reference/checks#list-check-suites-for-a-git-reference>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass

class CommitSearchResult(Commit):
    """
    This class represents CommitSearchResult.

    The reference can be found here
    https://docs.github.com/en/rest/reference/search#search-commits

    The OpenAPI schema can be found at

    - /components/schemas/commit-search-result-item

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'sha': self._sha.value, 'score': self._score.value})

    @property
    def score(self) -> float:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass