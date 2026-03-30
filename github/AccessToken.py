from __future__ import annotations
from datetime import datetime, timedelta, timezone
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class AccessToken(NonCompletableGithubObject):
    """
    This class represents access tokens.
    """
    _created: datetime

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'token': f'{self.token[:5]}...', 'scope': self.scope, 'type': self.type, 'expires_in': self.expires_in, 'refresh_token': f'{self.refresh_token[:5]}...' if self.refresh_token else None, 'refresh_token_expires_in': self.refresh_expires_in})

    @property
    def created(self) -> datetime:
        """
        :type: datetime
        """
        pass

    @property
    def expires_at(self) -> datetime | None:
        """
        :type: Optional[datetime]
        """
        pass

    @property
    def expires_in(self) -> int | None:
        """
        :type: Optional[int]
        """
        pass

    @property
    def refresh_expires_at(self) -> datetime | None:
        """
        :type: Optional[datetime]
        """
        pass

    @property
    def refresh_expires_in(self) -> int | None:
        """
        :type: Optional[int]
        """
        pass

    @property
    def refresh_token(self) -> str | None:
        """
        :type: Optional[string]
        """
        pass

    @property
    def scope(self) -> str:
        """
        :type: string
        """
        pass

    @property
    def token(self) -> str:
        """
        :type: string
        """
        pass

    @property
    def type(self) -> str:
        """
        :type: string
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass