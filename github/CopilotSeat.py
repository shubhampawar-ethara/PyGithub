from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.NamedUser
import github.Organization
import github.Team
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet, _NotSetType
if TYPE_CHECKING:
    from github.Organization import Organization

class CopilotSeat(NonCompletableGithubObject):
    """
    This class represents CopilotSeat.

    The reference can be found here
    https://docs.github.com/en/rest/copilot/copilot-user-management

    The OpenAPI schema can be found at

    - /components/schemas/copilot-seat-details

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'assignee': self._assignee.value})

    @property
    def assignee(self) -> github.NamedUser.NamedUser:
        pass

    @property
    def assigning_team(self) -> github.Team.Team:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def last_activity_at(self) -> datetime:
        pass

    @property
    def last_activity_editor(self) -> str:
        pass

    @property
    def last_authenticated_at(self) -> datetime:
        pass

    @property
    def organization(self) -> Organization:
        pass

    @property
    def pending_cancellation_date(self) -> datetime:
        pass

    @property
    def plan_type(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass