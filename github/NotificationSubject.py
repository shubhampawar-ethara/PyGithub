from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class NotificationSubject(NonCompletableGithubObject):
    """
    This class represents Subjects of Notifications.

    The reference can be found here
    https://docs.github.com/en/rest/reference/activity#list-notifications-for-the-authenticated-user

    The OpenAPI schema can be found at

    - /components/schemas/thread/properties/subject

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'title': self._title.value})

    @property
    def latest_comment_url(self) -> str:
        pass

    @property
    def title(self) -> str:
        pass

    @property
    def type(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass