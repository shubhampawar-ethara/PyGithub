from __future__ import annotations
import urllib.parse
from datetime import datetime
from typing import TYPE_CHECKING, Any
from typing_extensions import NotRequired, TypedDict
import github.Commit
import github.File
import github.IssueComment
import github.IssueEvent
import github.Label
import github.Milestone
import github.NamedUser
import github.Organization
import github.PaginatedList
import github.PullRequestComment
import github.PullRequestMergeStatus
import github.PullRequestPart
import github.PullRequestReview
import github.Team
import github.TimelineEvent
from github import Consts
from github.GithubObject import Attribute, CompletableGithubObject, NotSet, Opt, is_defined, is_optional, is_optional_list, is_undefined
from github.Issue import Issue
from github.PaginatedList import PaginatedList
if TYPE_CHECKING:
    from github.Commit import Commit
    from github.File import File
    from github.GitRef import GitRef
    from github.IssueComment import IssueComment
    from github.IssueEvent import IssueEvent
    from github.Label import Label
    from github.Milestone import Milestone
    from github.NamedUser import NamedUser
    from github.PullRequestComment import PullRequestComment
    from github.PullRequestMergeStatus import PullRequestMergeStatus
    from github.PullRequestPart import PullRequestPart
    from github.PullRequestReview import PullRequestReview
    from github.Team import Team
    from github.TimelineEvent import TimelineEvent

class ReviewComment(TypedDict):
    path: str
    position: NotRequired[int]
    body: str
    line: NotRequired[int]
    side: NotRequired[str]
    start_line: NotRequired[int]
    start_side: NotRequired[str]

class PullRequest(CompletableGithubObject):
    """
    This class represents PullRequests.

    The reference can be found here
    https://docs.github.com/en/rest/reference/pulls

    The OpenAPI schema can be found at

    - /components/schemas/pull-request
    - /components/schemas/pull-request-minimal
    - /components/schemas/pull-request-simple

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'number': self._number.value, 'title': self._title.value})

    @property
    def _links(self) -> dict[str, Any]:
        pass

    @property
    def active_lock_reason(self) -> str:
        pass

    @property
    def additions(self) -> int:
        pass

    @property
    def assignee(self) -> NamedUser:
        pass

    @property
    def assignees(self) -> list[NamedUser]:
        pass

    @property
    def author_association(self) -> str:
        pass

    @property
    def auto_merge(self) -> dict[str, Any]:
        pass

    @property
    def base(self) -> PullRequestPart:
        pass

    @property
    def body(self) -> str:
        pass

    @property
    def changed_files(self) -> int:
        pass

    @property
    def closed_at(self) -> datetime | None:
        pass

    @property
    def comments(self) -> int:
        pass

    @property
    def comments_url(self) -> str:
        pass

    @property
    def commits(self) -> int:
        pass

    @property
    def commits_url(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def deletions(self) -> int:
        pass

    @property
    def diff_url(self) -> str:
        pass

    @property
    def draft(self) -> bool:
        pass

    @property
    def head(self) -> PullRequestPart:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def issue_url(self) -> str:
        pass

    @property
    def labels(self) -> list[Label]:
        pass

    @property
    def locked(self) -> bool:
        pass

    @property
    def maintainer_can_modify(self) -> bool:
        pass

    @property
    def merge_commit_sha(self) -> str:
        pass

    @property
    def mergeable(self) -> bool:
        pass

    @property
    def mergeable_state(self) -> str:
        pass

    @property
    def merged(self) -> bool:
        pass

    @property
    def merged_at(self) -> datetime | None:
        pass

    @property
    def merged_by(self) -> NamedUser:
        pass

    @property
    def milestone(self) -> Milestone:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def number(self) -> int:
        pass

    @property
    def patch_url(self) -> str:
        pass

    @property
    def rebaseable(self) -> bool:
        pass

    @property
    def requested_reviewers(self) -> list[NamedUser]:
        pass

    @property
    def requested_teams(self) -> list[Team]:
        pass

    @property
    def review_comment_url(self) -> str:
        pass

    @property
    def review_comments(self) -> int:
        pass

    @property
    def review_comments_url(self) -> str:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def statuses_url(self) -> str:
        pass

    @property
    def title(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime | None:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def user(self) -> NamedUser:
        pass

    def as_issue(self) -> Issue:
        """
        :calls: `GET /repos/{owner}/{repo}/issues/{issue_number} <https://docs.github.com/en/rest/reference/issues>`_
        """
        pass

    def create_comment(self, body: str, commit: github.Commit.Commit, path: str, position: int) -> PullRequestComment:
        """
        :calls: `POST /repos/{owner}/{repo}/pulls/{pull_number}/comments <https://docs.github.com/en/rest/reference/pulls#review-comments>`_
        """
        pass

    def create_review_comment(self, body: str, commit: github.Commit.Commit | str, path: str, line: Opt[int]=NotSet, side: Opt[str]=NotSet, start_line: Opt[int]=NotSet, start_side: Opt[str]=NotSet, in_reply_to: Opt[int]=NotSet, subject_type: Opt[str]=NotSet, as_suggestion: bool=False) -> PullRequestComment:
        """
        :calls: `POST /repos/{owner}/{repo}/pulls/{pull_number}/comments <https://docs.github.com/en/rest/reference/pulls#review-comments>`_
        """
        pass

    def create_review_comment_reply(self, comment_id: int, body: str) -> PullRequestComment:
        """
        :calls: `POST /repos/{owner}/{repo}/pulls/{pull_number}/comments/{comment_id}/replies <https://docs.github.com/en/rest/reference/pulls#review-comments>`_
        """
        pass

    def create_issue_comment(self, body: str) -> IssueComment:
        """
        :calls: `POST /repos/{owner}/{repo}/issues/{issue_number}/comments <https://docs.github.com/en/rest/reference/issues#comments>`_
        """
        pass

    def create_review(self, commit: Opt[github.Commit.Commit]=NotSet, body: Opt[str]=NotSet, event: Opt[str]=NotSet, comments: Opt[list[ReviewComment]]=NotSet) -> PullRequestReview:
        """
        :calls: `POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews <https://docs.github.com/en/free-pro-team@latest/rest/pulls/reviews?apiVersion=2022-11-28#create-a-review-for-a-pull-request>`_
        """
        pass

    def create_review_request(self, reviewers: Opt[list[str] | str]=NotSet, team_reviewers: Opt[list[str] | str]=NotSet) -> None:
        """
        :calls: `POST /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers <https://docs.github.com/en/rest/reference/pulls#review-requests>`_
        """
        pass

    def delete_review_request(self, reviewers: Opt[list[str] | str]=NotSet, team_reviewers: Opt[list[str] | str]=NotSet) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers <https://docs.github.com/en/rest/reference/pulls#review-requests>`_
        """
        pass

    def edit(self, title: Opt[str]=NotSet, body: Opt[str]=NotSet, state: Opt[str]=NotSet, base: Opt[str]=NotSet, maintainer_can_modify: Opt[bool]=NotSet) -> None:
        """
        :calls: `PATCH /repos/{owner}/{repo}/pulls/{pull_number} <https://docs.github.com/en/rest/reference/pulls>`_
        """
        pass

    def get_comment(self, id: int) -> PullRequestComment:
        """
        :calls: `GET /repos/{owner}/{repo}/pulls/comments/{comment_id} <https://docs.github.com/en/rest/reference/pulls#review-comments>`_
        """
        pass

    def get_review_comment(self, id: int) -> PullRequestComment:
        """
        :calls: `GET /repos/{owner}/{repo}/pulls/comments/{comment_id} <https://docs.github.com/en/rest/reference/pulls#review-comments>`_
        """
        pass

    def get_comments(self, sort: Opt[str]=NotSet, direction: Opt[str]=NotSet, since: Opt[datetime]=NotSet) -> PaginatedList[PullRequestComment]:
        """
        Warning: this only returns review comments. For normal conversation comments, use get_issue_comments.

        :calls: `GET /repos/{owner}/{repo}/pulls/{pull_number}/comments <https://docs.github.com/en/rest/reference/pulls#review-comments>`_
        :param sort: string 'created' or 'updated'
        :param direction: string 'asc' or 'desc'
        :param since: datetime
        """
        pass

    def get_review_comments(self, *, sort: Opt[str]=NotSet, direction: Opt[str]=NotSet, since: Opt[datetime]=NotSet) -> PaginatedList[PullRequestComment]:
        """
        :calls: `GET /repos/{owner}/{repo}/pulls/{pull_number}/comments <https://docs.github.com/en/rest/reference/pulls#review-comments>`_
        :param sort: string 'created' or 'updated'
        :param direction: string 'asc' or 'desc'
        :param since: datetime
        """
        pass

    def get_single_review_comments(self, id: int) -> PaginatedList[PullRequestComment]:
        """
        :calls: `GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/comments <https://docs.github.com/en/rest/reference/pulls#reviews>`_
        """
        pass

    def get_commits(self) -> PaginatedList[Commit]:
        """
        :calls: `GET /repos/{owner}/{repo}/pulls/{pull_number}/commits <https://docs.github.com/en/rest/reference/pulls>`_
        """
        pass

    def get_files(self) -> PaginatedList[File]:
        """
        :calls: `GET /repos/{owner}/{repo}/pulls/{pull_number}/files <https://docs.github.com/en/rest/reference/pulls>`_
        """
        pass

    def get_issue_comment(self, id: int) -> IssueComment:
        """
        :calls: `GET /repos/{owner}/{repo}/issues/comments/{comment_id} <https://docs.github.com/en/rest/reference/issues#comments>`_
        """
        pass

    def get_issue_comments(self) -> PaginatedList[IssueComment]:
        """
        :calls: `GET /repos/{owner}/{repo}/issues/{issue_number}/comments <https://docs.github.com/en/rest/reference/issues#comments>`_
        """
        pass

    def get_issue_events(self) -> PaginatedList[IssueEvent]:
        """
        :calls: `GET /repos/{owner}/{repo}/issues/{issue_number}/events <https://docs.github.com/en/rest/reference/issues#events>`_
        :rtype: :class:`github.PaginatedList.PaginatedList` of :class:`github.IssueEvent.IssueEvent`
        """
        pass

    def get_issue_timeline(self) -> PaginatedList[TimelineEvent]:
        """
        :calls `GET /repos/{owner}/{repo}/issues/{issue_number}/timeline <https://docs.github.com/en/rest/reference/issues#timeline>`_
        :rtype: :class:`github.PaginatedList.PaginatedList` of :class:`github.TimelineEvent`
        """
        pass

    def get_review(self, id: int) -> PullRequestReview:
        """
        :calls: `GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id} <https://docs.github.com/en/rest/reference/pulls#reviews>`_
        :param id: integer
        :rtype: :class:`github.PullRequestReview.PullRequestReview`
        """
        pass

    def get_reviews(self) -> PaginatedList[PullRequestReview]:
        """
        :calls: `GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews <https://docs.github.com/en/rest/reference/pulls#reviews>`_
        :rtype: :class:`github.PaginatedList.PaginatedList` of :class:`github.PullRequestReview.PullRequestReview`
        """
        pass

    def get_review_requests(self) -> tuple[PaginatedList[NamedUser], PaginatedList[Team]]:
        """
        :calls: `GET /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers <https://docs.github.com/en/rest/reference/pulls#review-requests>`_
        :rtype: tuple of :class:`github.PaginatedList.PaginatedList` of :class:`github.NamedUser.NamedUser` and of :class:`github.PaginatedList.PaginatedList` of :class:`github.Team.Team`
        """
        pass

    def get_labels(self) -> PaginatedList[Label]:
        """
        :calls: `GET /repos/{owner}/{repo}/issues/{issue_number}/labels <https://docs.github.com/en/rest/reference/issues#labels>`_
        """
        pass

    def add_to_labels(self, *labels: github.Label.Label | str) -> None:
        """
        :calls: `POST /repos/{owner}/{repo}/issues/{issue_number}/labels <https://docs.github.com/en/rest/reference/issues#labels>`_
        """
        pass

    def delete_labels(self) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/issues/{issue_number}/labels <https://docs.github.com/en/rest/reference/issues#labels>`_
        """
        pass

    def remove_from_labels(self, label: github.Label.Label | str) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/issues/{issue_number}/labels/{name} <https://docs.github.com/en/rest/reference/issues#labels>`_
        """
        pass

    def set_labels(self, *labels: github.Label.Label | str) -> None:
        """
        :calls: `PUT /repos/{owner}/{repo}/issues/{issue_number}/labels <https://docs.github.com/en/rest/reference/issues#labels>`_
        """
        pass

    def is_merged(self) -> bool:
        """
        :calls: `GET /repos/{owner}/{repo}/pulls/{pull_number}/merge <https://docs.github.com/en/rest/reference/pulls>`_
        """
        pass

    def restore_branch(self) -> GitRef:
        """
        Convenience function that calls :meth:`Repository.create_git_ref` :rtype: :class:`github.GitRef.GitRef`
        """
        pass

    def delete_branch(self, force: bool=False) -> None:
        """
        Convenience function that calls :meth:`GitRef.delete` :rtype: bool.
        """
        pass

    def enable_automerge(self, merge_method: Opt[str]='MERGE', author_email: Opt[str]=NotSet, client_mutation_id: Opt[str]=NotSet, commit_body: Opt[str]=NotSet, commit_headline: Opt[str]=NotSet, expected_head_oid: Opt[str]=NotSet) -> dict[str, Any]:
        """
        :calls: `POST /graphql <https://docs.github.com/en/graphql>`_ with a mutation to enable pull request auto merge
            <https://docs.github.com/en/graphql/reference/mutations#enablepullrequestautomerge>
        """
        pass

    def disable_automerge(self, client_mutation_id: Opt[str]=NotSet) -> dict[str, Any]:
        """
        :calls: `POST /graphql <https://docs.github.com/en/graphql>`_ with a mutation to disable pull request auto merge
            <https://docs.github.com/en/graphql/reference/mutations#disablepullrequestautomerge>
        """
        pass

    def merge(self, commit_message: Opt[str]=NotSet, commit_title: Opt[str]=NotSet, merge_method: Opt[str]=NotSet, sha: Opt[str]=NotSet, delete_branch: bool=False) -> PullRequestMergeStatus:
        """
        :calls: `PUT /repos/{owner}/{repo}/pulls/{pull_number}/merge <https://docs.github.com/en/rest/reference/pulls>`_
        """
        pass

    def add_to_assignees(self, *assignees: github.NamedUser.NamedUser | str) -> None:
        """
        :calls: `POST /repos/{owner}/{repo}/issues/{issue_number}/assignees <https://docs.github.com/en/rest/issues/assignees?apiVersion=2022-11-28#add-assignees-to-an-issue>`_
        """
        pass

    def remove_from_assignees(self, *assignees: github.NamedUser.NamedUser | str) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/issues/{issue_number}/assignees <https://docs.github.com/en/rest/reference/issues#assignees>`_
        """
        pass

    def update_branch(self, expected_head_sha: Opt[str]=NotSet) -> bool:
        """
        :calls `PUT /repos/{owner}/{repo}/pulls/{pull_number}/update-branch <https://docs.github.com/en/rest/reference/pulls>`_
        """
        pass

    def convert_to_draft(self, client_mutation_id: Opt[str]=NotSet) -> dict[str, Any]:
        """
        :calls: `POST /graphql <https://docs.github.com/en/graphql>`_ to convert pull request to draft
            <https://docs.github.com/en/graphql/reference/mutations#convertpullrequesttodraft>
        """
        pass

    def mark_ready_for_review(self, client_mutation_id: Opt[str]=NotSet) -> dict[str, Any]:
        """
        :calls: `POST /graphql <https://docs.github.com/en/graphql>`_ to mark pull request ready for review
            <https://docs.github.com/en/graphql/reference/mutations#markpullrequestreadyforreview>
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass