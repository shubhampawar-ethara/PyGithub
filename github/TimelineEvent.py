from __future__ import annotations
from datetime import datetime
from typing import Any
import github.GithubObject
import github.NamedUser
import github.TimelineEventSource
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class TimelineEvent(NonCompletableGithubObject):
    """
    This class represents IssueTimelineEvents.

    The reference can be found here
    https://docs.github.com/en/rest/reference/issues#timeline

    The OpenAPI schema can be found at

    - /components/schemas/timeline-issue-events

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value})

    @property
    def actor(self) -> github.NamedUser.NamedUser:
        pass

    @property
    def author_association(self) -> str | None:
        pass

    @property
    def body(self) -> str | None:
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
    def event(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def source(self) -> github.TimelineEventSource.TimelineEventSource | None:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass