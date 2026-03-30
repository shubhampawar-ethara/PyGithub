from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.Issue
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.Issue import Issue

class TimelineEventSource(NonCompletableGithubObject):
    """
    This class represents IssueTimelineEventSource.

    The reference can be found here
    https://docs.github.com/en/rest/reference/issues#timeline

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'type': self._type.value})

    @property
    def issue(self) -> Issue:
        pass

    @property
    def type(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass