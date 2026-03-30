from __future__ import annotations
from datetime import datetime
from typing import Any
import github.GithubObject
import github.WorkflowStep
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class WorkflowJob(CompletableGithubObject):
    """
    This class represents Workflow Jobs.

    The reference can be found here
    https://docs.github.com/en/rest/reference/actions#workflow-jobs

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'url': self._url.value})

    @property
    def check_run_url(self) -> str:
        pass

    @property
    def completed_at(self) -> datetime:
        pass

    @property
    def conclusion(self) -> str | None:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def head_branch(self) -> str:
        pass

    @property
    def head_sha(self) -> str:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def labels(self) -> list[str]:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def run_attempt(self) -> int:
        pass

    @property
    def run_id(self) -> int:
        pass

    @property
    def run_url(self) -> str:
        pass

    @property
    def runner_group_id(self) -> int:
        pass

    @property
    def runner_group_name(self) -> str:
        pass

    @property
    def runner_id(self) -> int:
        pass

    @property
    def runner_name(self) -> str:
        pass

    @property
    def started_at(self) -> datetime:
        pass

    @property
    def status(self) -> str:
        pass

    @property
    def steps(self) -> list[github.WorkflowStep.WorkflowStep]:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def workflow_name(self) -> str:
        pass

    def logs_url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass