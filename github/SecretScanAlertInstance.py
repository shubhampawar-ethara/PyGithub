from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class SecretScanAlertInstance(NonCompletableGithubObject):
    """
    This class represents secret scanning alert instances.

    The reference can be found here
    https://docs.github.com/en/rest/reference/secret-scanning.

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'path': self.path, 'start_line': self.start_line, 'start_column': self.start_column, 'end_line': self.end_line, 'end_column': self.end_column})

    def __str__(self) -> str:
        return f'{self.path} @ l{self.start_line}:c{self.start_column}-l{self.end_line}:c{self.end_column}'

    @property
    def blob_sha(self) -> str:
        pass

    @property
    def blob_url(self) -> str:
        pass

    @property
    def commit_sha(self) -> str:
        pass

    @property
    def commit_url(self) -> str:
        pass

    @property
    def end_column(self) -> int:
        pass

    @property
    def end_line(self) -> int:
        pass

    @property
    def path(self) -> str:
        pass

    @property
    def start_column(self) -> int:
        pass

    @property
    def start_line(self) -> int:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass