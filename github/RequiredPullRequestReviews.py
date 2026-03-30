from __future__ import annotations
from typing import TYPE_CHECKING, Any
from typing_extensions import deprecated
import github.GithubApp
import github.NamedUser
import github.Team
from github.GithubObject import Attribute, CompletableGithubObject, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.GithubApp import GithubApp
    from github.NamedUser import NamedUser
    from github.Team import Team

class BypassPullRequestAllowances(NonCompletableGithubObject):
    """
    This class represents BypassPullRequestAllowances.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#get-pull-request-review-protection

    The OpenAPI schema can be found at

    - /components/schemas/protected-branch-pull-request-review/properties/bypass_pull_request_allowances
    - /components/schemas/protected-branch/properties/required_pull_request_reviews/properties/bypass_pull_request_allowances

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'apps': self._apps.value, 'teams': self._teams.value, 'users': self._users.value})

    @property
    def apps(self) -> list[GithubApp]:
        pass

    @property
    def teams(self) -> list[Team]:
        pass

    @property
    def users(self) -> list[NamedUser]:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass

class DismissalRestrictions(NonCompletableGithubObject):
    """
    This class represents DismissalRestrictions.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#get-pull-request-review-protection

    The OpenAPI schema can be found at

    - /components/schemas/protected-branch-pull-request-review/properties/dismissal_restrictions
    - /components/schemas/protected-branch/properties/required_pull_request_reviews/properties/dismissal_restrictions

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'apps': self._apps.value, 'teams': self._teams.value, 'users': self._users.value})

    @property
    def apps(self) -> list[GithubApp]:
        pass

    @property
    def teams(self) -> list[Team]:
        pass

    @property
    def teams_url(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def users(self) -> list[NamedUser]:
        pass

    @property
    def users_url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass

class RequiredPullRequestReviews(CompletableGithubObject):
    """
    This class represents Required Pull Request Reviews.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#get-pull-request-review-protection

    The OpenAPI schema can be found at

    - /components/schemas/protected-branch-pull-request-review
    - /components/schemas/protected-branch/properties/required_pull_request_reviews

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'url': self._url.value, 'dismiss_stale_reviews': self._dismiss_stale_reviews.value, 'require_code_owner_reviews': self._require_code_owner_reviews.value, 'require_last_push_approval': self._require_last_push_approval.value})

    @property
    def bypass_pull_request_allowances(self) -> BypassPullRequestAllowances:
        pass

    @property
    def dismiss_stale_reviews(self) -> bool:
        pass

    @property
    def dismissal_restrictions(self) -> DismissalRestrictions:
        pass

    @property
    @deprecated('Use dismissal_restrictions.teams')
    def dismissal_teams(self) -> list[Team]:
        pass

    @property
    @deprecated('Use dismissal_restrictions.users')
    def dismissal_users(self) -> list[NamedUser]:
        pass

    @property
    def require_code_owner_reviews(self) -> bool:
        pass

    @property
    def require_last_push_approval(self) -> bool:
        pass

    @property
    def required_approving_review_count(self) -> int:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass