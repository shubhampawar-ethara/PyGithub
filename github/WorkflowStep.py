from __future__ import annotations
from datetime import datetime
from typing import Any
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class WorkflowStep(CompletableGithubObject):
    """
    This class represents steps in a Workflow Job.

    The reference can be found here
    https://docs.github.com/en/rest/reference/actions#workflow-jobs

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'number': self._number.value, 'name': self._name.value})

    @property
    def completed_at(self) -> datetime:
        pass

    @property
    def conclusion(self) -> str:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def number(self) -> int:
        pass

    @property
    def started_at(self) -> datetime:
        pass

    @property
    def status(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass