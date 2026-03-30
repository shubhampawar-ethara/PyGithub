from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.GithubObject
import github.NamedUser
import github.RequiredPullRequestReviews
import github.RequiredStatusChecks
import github.Team
from github.GithubObject import Attribute, NotSet, Opt, is_defined
from github.PaginatedList import PaginatedList
if TYPE_CHECKING:
    from github.NamedUser import NamedUser
    from github.RequiredPullRequestReviews import RequiredPullRequestReviews
    from github.RequiredStatusChecks import RequiredStatusChecks
    from github.Team import Team

class BranchProtection(github.GithubObject.CompletableGithubObject):
    """
    This class represents Branch Protection.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#get-branch-protection

    The OpenAPI schema can be found at

    - /components/schemas/branch-protection
    - /components/schemas/protected-branch

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'url': self._url.value})

    @property
    def allow_deletions(self) -> bool:
        pass

    @property
    def allow_force_pushes(self) -> bool:
        pass

    @property
    def allow_fork_syncing(self) -> bool:
        pass

    @property
    def block_creations(self) -> bool:
        pass

    @property
    def enabled(self) -> bool:
        pass

    @property
    def enforce_admins(self) -> bool:
        pass

    @property
    def lock_branch(self) -> bool:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def protection_url(self) -> str:
        pass

    @property
    def required_conversation_resolution(self) -> bool:
        pass

    @property
    def required_linear_history(self) -> bool:
        pass

    @property
    def required_pull_request_reviews(self) -> RequiredPullRequestReviews:
        pass

    @property
    def required_signatures(self) -> bool:
        pass

    @property
    def required_status_checks(self) -> RequiredStatusChecks:
        pass

    @property
    def restrictions(self) -> dict[str, Any]:
        pass

    @property
    def url(self) -> str:
        pass

    def get_user_push_restrictions(self) -> PaginatedList[NamedUser] | None:
        pass

    def get_team_push_restrictions(self) -> PaginatedList[Team] | None:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass