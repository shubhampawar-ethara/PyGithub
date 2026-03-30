from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class CheckRunAnnotation(NonCompletableGithubObject):
    """
    This class represents check run annotations.

    The reference can be found here: https://docs.github.com/en/rest/reference/checks#list-check-run-annotations

    The OpenAPI schema can be found at

    - /components/schemas/check-annotation

    .. warning::

        As of Feb 2025 according to GitHub Support
        "The Checks API does not support Fine-Grained PATs or classic PATs,
        only GitHub Apps can use the Checks API". Because of this you may see
        empty ``.title`` attribute. See
        https://github.com/PyGithub/PyGithub/issues/3227

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'title': self._title.value})

    @property
    def annotation_level(self) -> str:
        pass

    @property
    def blob_href(self) -> str:
        pass

    @property
    def end_column(self) -> int:
        pass

    @property
    def end_line(self) -> int:
        pass

    @property
    def message(self) -> str:
        pass

    @property
    def path(self) -> str:
        pass

    @property
    def raw_details(self) -> str:
        pass

    @property
    def start_column(self) -> int:
        pass

    @property
    def start_line(self) -> int:
        pass

    @property
    def title(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass