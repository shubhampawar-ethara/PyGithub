from __future__ import annotations
from datetime import datetime
from typing import Any
import github.GithubObject
import github.Issue
import github.NotificationSubject
import github.PullRequest
import github.Repository
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class Notification(CompletableGithubObject):
    """
    This class represents Notifications.

    The reference can be found here
    https://docs.github.com/en/rest/reference/activity#notifications

    The OpenAPI schema can be found at

    - /components/schemas/thread

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'subject': self._subject.value})

    @property
    def id(self) -> str:
        pass

    @property
    def last_read_at(self) -> datetime:
        pass

    @property
    def reason(self) -> str:
        pass

    @property
    def repository(self) -> github.Repository.Repository:
        pass

    @property
    def subject(self) -> github.NotificationSubject.NotificationSubject:
        pass

    @property
    def subscription_url(self) -> str:
        pass

    @property
    def unread(self) -> bool:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def mark_as_read(self) -> None:
        """
        :calls: `PATCH /notifications/threads/{thread_id} <https://docs.github.com/en/rest/reference/activity#notifications>`_
        """
        pass

    def mark_as_done(self) -> None:
        """
        :calls: `DELETE /notifications/threads/{thread_id} <https://docs.github.com/en/rest/reference/activity#notifications>`_
        """
        pass

    def get_pull_request(self) -> github.PullRequest.PullRequest:
        pass

    def get_issue(self) -> github.Issue.Issue:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass