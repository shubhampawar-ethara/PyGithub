from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github
import github.Label
import github.NamedUser
import github.Reaction
import github.Repository
import github.RepositoryDiscussionCategory
import github.RepositoryDiscussionComment
from github.DiscussionBase import DiscussionBase
from github.GithubObject import Attribute, GraphQlObject, NotSet, as_rest_api_attributes, as_rest_api_attributes_list, is_undefined
from github.PaginatedList import PaginatedList
if TYPE_CHECKING:
    from github.Label import Label
    from github.NamedUser import NamedUser
    from github.Reaction import Reaction
    from github.Repository import Repository
    from github.RepositoryDiscussionCategory import RepositoryDiscussionCategory
    from github.RepositoryDiscussionComment import RepositoryDiscussionComment

class RepositoryDiscussion(GraphQlObject, DiscussionBase):
    """
    This class represents GraphQL Discussion.

    The reference can be found here
    https://docs.github.com/en/graphql/reference/objects#discussion

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def answer(self) -> RepositoryDiscussionComment | None:
        pass

    @property
    def body_text(self) -> str:
        pass

    @property
    def category(self) -> RepositoryDiscussionCategory:
        pass

    @property
    def database_id(self) -> int:
        pass

    @property
    def editor(self) -> NamedUser:
        pass

    @property
    def id(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def repository(self) -> Repository:
        pass

    def get_comments(self, comment_graphql_schema: str) -> PaginatedList[RepositoryDiscussionComment]:
        pass

    def get_labels(self) -> PaginatedList[Label]:
        pass

    def get_reactions(self) -> PaginatedList[Reaction]:
        pass

    def add_comment(self, body: str, reply_to: RepositoryDiscussionComment | str | None=None, output_schema: str='id') -> RepositoryDiscussionComment:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass