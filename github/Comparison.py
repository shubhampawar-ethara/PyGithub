from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.Commit
import github.File
from github.GithubObject import Attribute, CompletableGithubObjectWithPaginatedProperty, NotSet
from github.PaginatedList import PaginatedList
if TYPE_CHECKING:
    from github.Commit import Commit

class Comparison(CompletableGithubObjectWithPaginatedProperty):
    """
    This class represents Comparisons.

    The reference can be found here
    https://docs.github.com/en/rest/commits/commits#compare-two-commits

    This class has a `paginated property <https://pygithub.readthedocs.io/en/stable/utilities.html#classes-with-paginated-properties>`_.
    For details, see :meth:`Comparison.commits` or :meth:`Comparison.get_commits`.

    The OpenAPI schema can be found at

    - /components/schemas/commit-comparison

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'url': self._url.value})

    @property
    def ahead_by(self) -> int:
        pass

    @property
    def base_commit(self) -> Commit:
        pass

    @property
    def behind_by(self) -> int:
        pass

    @property
    def commits(self) -> PaginatedList[Commit]:
        """
        This is a `paginated property <https://pygithub.readthedocs.io/en/stable/utilities.html#classes-with-paginated-properties>`_.

        Iterating over this paginated list may fetch multiple pages. The size of these pages can be controlled via
        the ``…_per_page`` parameter of :meth:`github.Repository.Repository.compare`,
        :meth:`github.Comparison.Comparison.get_commits`, or :meth:`github.Github`.

        If no ``per_page`` is given, the default page size is 250. The maximum is 1000.

        At most 10000 commits can be retrieved.
        """
        pass

    @property
    def diff_url(self) -> str:
        pass

    @property
    def files(self) -> list[github.File.File]:
        """
        Only the first 300 changed files.
        """
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def merge_base_commit(self) -> Commit:
        pass

    @property
    def patch_url(self) -> str:
        pass

    @property
    def permalink_url(self) -> str:
        pass

    @property
    def status(self) -> str:
        pass

    @property
    def total_commits(self) -> int:
        pass

    def get_commits(self, *, comparison_commits_per_page: int | None=None) -> PaginatedList[Commit]:
        """
        :calls: `GET /repos/{owner}/{repo}/compare/{base...:head} <https://docs.github.com/en/rest/commits/commits#compare-two-commits>`_

        Identical to calling :meth:`github.Comparison.Comparison.commits`, except that this uses the given ``per_page`` value.

        For more details, see :meth:`github.Comparison.Comparison.commits`.

        :param comparison_commits_per_page: int Number of commits retrieved per page.
               Iterating over the commits will fetch pages of this size. The default page size is 250, the maximum is 1000.
               At most 10000 commits can be retrieved.
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass