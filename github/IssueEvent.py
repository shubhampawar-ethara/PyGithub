from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.GithubApp
import github.GithubObject
import github.Issue
import github.Label
import github.Milestone
import github.NamedUser
import github.Organization
import github.Team
from github.GithubObject import Attribute, CompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.GithubApp import GithubApp
    from github.Issue import Issue
    from github.Label import Label
    from github.Milestone import Milestone
    from github.NamedUser import NamedUser
    from github.Organization import Organization
    from github.Team import Team

class IssueEvent(CompletableGithubObject):
    """
    This class represents IssueEvents.

    The reference can be found here
    https://docs.github.com/en/rest/reference/issues#events

    The OpenAPI schema can be found at

    - /components/schemas/issue-event
    - /components/schemas/issue-event-for-issue

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value})

    @property
    def actor(self) -> NamedUser | Organization:
        pass

    @property
    def assignee(self) -> NamedUser | Organization:
        pass

    @property
    def assigner(self) -> NamedUser | Organization:
        pass

    @property
    def author_association(self) -> dict[str, Any]:
        pass

    @property
    def commit_id(self) -> str:
        pass

    @property
    def commit_url(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def dismissed_review(self) -> dict:
        pass

    @property
    def event(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def issue(self) -> Issue:
        pass

    @property
    def label(self) -> Label:
        pass

    @property
    def lock_reason(self) -> str:
        pass

    @property
    def milestone(self) -> Milestone:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def performed_via_github_app(self) -> GithubApp:
        pass

    @property
    def project_card(self) -> dict[str, Any]:
        pass

    @property
    def rename(self) -> dict:
        pass

    @property
    def requested_reviewer(self) -> NamedUser | Organization:
        pass

    @property
    def requested_team(self) -> Team:
        pass

    @property
    def review_requester(self) -> NamedUser | Organization:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass