from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.NamedUser
import github.Reaction
from github.DiscussionCommentBase import DiscussionCommentBase
from github.GithubObject import Attribute, GraphQlObject, NotSet, as_rest_api_attributes, as_rest_api_attributes_list, is_defined
from github.PaginatedList import PaginatedList
if TYPE_CHECKING:
    from github.NamedUser import NamedUser
    from github.Reaction import Reaction
    from github.RepositoryDiscussion import RepositoryDiscussion

class RepositoryDiscussionComment(GraphQlObject, DiscussionCommentBase):
    """
    This class represents GraphQL DiscussionComment.

    The reference can be found here
    https://docs.github.com/en/graphql/reference/objects#discussioncomment

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def body_text(self) -> str:
        pass

    @property
    def database_id(self) -> int:
        pass

    @property
    def discussion(self) -> RepositoryDiscussion:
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

    def get_reactions(self) -> PaginatedList[Reaction]:
        pass

    def get_replies(self) -> PaginatedList[RepositoryDiscussionComment]:
        pass

    def edit(self, body: str, output_schema: str='id') -> RepositoryDiscussionComment:
        pass

    def delete(self, output_schema: str='id') -> RepositoryDiscussionComment:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass