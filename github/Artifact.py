from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.WorkflowRun
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.WorkflowRun import WorkflowRun

class Artifact(NonCompletableGithubObject):
    """
    This class represents an Artifact of Github Run.

    The OpenAPI schema can be found at

    - /components/schemas/artifact

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'name': self._name.value, 'id': self._id.value})

    @property
    def archive_download_url(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def digest(self) -> str:
        pass

    @property
    def expired(self) -> bool:
        pass

    @property
    def expires_at(self) -> datetime:
        pass

    @property
    def head_sha(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def size_in_bytes(self) -> int:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def workflow_run(self) -> WorkflowRun:
        pass

    def delete(self) -> bool:
        """
        :calls: `DELETE /repos/{owner}/{repo}/actions/artifacts/{artifact_id} <https://docs.github.com/en/rest/actions/artifacts#delete-an-artifact>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass