from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class CheckRunOutput(NonCompletableGithubObject):
    """
    This class represents the output of check run.

    The OpenAPI schema can be found at

    - /components/schemas/check-run/properties/output

    .. warning::

        As of Feb 2025 according to GitHub Support
        "The Checks API does not support Fine-Grained PATs or classic PATs,
        only GitHub Apps can use the Checks API". Because of this you may see
        empty ``.summary``, ``.text`` or ``.title`` attributes. See
        https://github.com/PyGithub/PyGithub/issues/3227

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'title': self._title.value})

    @property
    def annotations_count(self) -> int:
        pass

    @property
    def annotations_url(self) -> str:
        pass

    @property
    def summary(self) -> str:
        pass

    @property
    def text(self) -> str:
        pass

    @property
    def title(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass