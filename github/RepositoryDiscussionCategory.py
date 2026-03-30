from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.Reaction
from github.GithubObject import Attribute, GraphQlObject, NonCompletableGithubObject, NotSet, as_rest_api_attributes
if TYPE_CHECKING:
    from github.Repository import Repository

class RepositoryDiscussionCategory(GraphQlObject, NonCompletableGithubObject):
    """
    This class represents GraphQL DiscussionCategory.

    The reference can be found here
    https://docs.github.com/en/graphql/reference/objects#discussioncategory

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    def emoji(self) -> str:
        pass

    @property
    def emoji_html(self) -> str:
        pass

    @property
    def id(self) -> str:
        pass

    @property
    def is_answerable(self) -> bool:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def repository(self) -> Repository:
        pass

    @property
    def slug(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass