from __future__ import annotations
from datetime import datetime
from typing import Any
import github.GithubObject
import github.NamedUser
import github.Organization
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class PullRequestReview(NonCompletableGithubObject):
    """
    This class represents PullRequestReviews.

    The reference can be found here
    https://docs.github.com/en/rest/reference/pulls#reviews

    The OpenAPI schema can be found at

    - /components/schemas/pull-request-review

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'user': self._user.value})

    @property
    def author_association(self) -> str:
        pass

    @property
    def body(self) -> str:
        pass

    @property
    def body_html(self) -> str:
        pass

    @property
    def body_text(self) -> str:
        pass

    @property
    def commit_id(self) -> str:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def pull_request_url(self) -> str:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def submitted_at(self) -> datetime:
        pass

    @property
    def user(self) -> github.NamedUser.NamedUser:
        pass

    def dismiss(self, message: str) -> None:
        """
        :calls: `PUT /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/dismissals <https://docs.github.com/en/rest/reference/pulls#reviews>`_
        """
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id} <https://developer.github.com/v3/pulls/reviews/>`_
        """
        pass

    def edit(self, body: str) -> None:
        """
        :calls: `PUT /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}
                <https://docs.github.com/en/rest/pulls/reviews#update-a-review-for-a-pull-request>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass