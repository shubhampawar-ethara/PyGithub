from __future__ import annotations
import urllib.parse
from datetime import datetime, timezone
from typing import TYPE_CHECKING, Any, NamedTuple
import github.Authorization
import github.Event
import github.Gist
import github.GithubObject
import github.Invitation
import github.Issue
import github.Membership
import github.Migration
import github.NamedUser
import github.Notification
import github.Organization
import github.Plan
import github.Repository
import github.UserKey
from github import Consts
from github.GithubObject import Attribute, CompletableGithubObject, NotSet, Opt, is_defined, is_optional, is_optional_list, is_undefined
from github.PaginatedList import PaginatedList
if TYPE_CHECKING:
    from github.Authorization import Authorization
    from github.Event import Event
    from github.Gist import Gist
    from github.InputFileContent import InputFileContent
    from github.Installation import Installation
    from github.Invitation import Invitation
    from github.Issue import Issue
    from github.Label import Label
    from github.Membership import Membership
    from github.Migration import Migration
    from github.NamedUser import NamedUser
    from github.Notification import Notification
    from github.Organization import Organization
    from github.Plan import Plan
    from github.Project import Project
    from github.Repository import Repository
    from github.Team import Team
    from github.UserKey import UserKey

class EmailData(NamedTuple):
    """
    This class represents EmailData.

    The reference can be found here
    http://docs.github.com/en/rest/reference/users#emails

    The OpenAPI schema can be found at

    - /components/schemas/email

    """
    email: str
    primary: bool
    verified: bool
    visibility: str

class AuthenticatedUser(CompletableGithubObject):
    """
    This class represents AuthenticatedUsers as returned by https://docs.github.com/en/rest/reference/users#get-the-authenticated-user

    An AuthenticatedUser object can be created by calling ``get_user()`` on a Github object.

    The OpenAPI schema can be found at

    - /components/schemas/private-user
    - /components/schemas/public-user

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'login': self._login.value})

    @property
    def avatar_url(self) -> str:
        pass

    @property
    def bio(self) -> str:
        pass

    @property
    def blog(self) -> str:
        pass

    @property
    def business_plus(self) -> bool:
        pass

    @property
    def collaborators(self) -> int:
        pass

    @property
    def company(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def disk_usage(self) -> int:
        pass

    @property
    def email(self) -> str:
        pass

    @property
    def events_url(self) -> str:
        pass

    @property
    def followers(self) -> int:
        pass

    @property
    def followers_url(self) -> str:
        pass

    @property
    def following(self) -> int:
        pass

    @property
    def following_url(self) -> str:
        pass

    @property
    def gists_url(self) -> str:
        pass

    @property
    def gravatar_id(self) -> str:
        pass

    @property
    def hireable(self) -> bool:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def ldap_dn(self) -> str:
        pass

    @property
    def location(self) -> str:
        pass

    @property
    def login(self) -> str:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def notification_email(self) -> str:
        pass

    @property
    def organizations_url(self) -> str:
        pass

    @property
    def owned_private_repos(self) -> int:
        pass

    @property
    def plan(self) -> Plan:
        pass

    @property
    def private_gists(self) -> int:
        pass

    @property
    def public_gists(self) -> int:
        pass

    @property
    def public_repos(self) -> int:
        pass

    @property
    def received_events_url(self) -> str:
        pass

    @property
    def repos_url(self) -> str:
        pass

    @property
    def site_admin(self) -> bool:
        pass

    @property
    def starred_url(self) -> str:
        pass

    @property
    def subscriptions_url(self) -> str:
        pass

    @property
    def total_private_repos(self) -> int:
        pass

    @property
    def twitter_username(self) -> str:
        pass

    @property
    def two_factor_authentication(self) -> bool:
        pass

    @property
    def type(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def user_view_type(self) -> str:
        pass

    def add_to_emails(self, *emails: str) -> None:
        """
        :calls: `POST /user/emails <http://docs.github.com/en/rest/reference/users#emails>`_
        """
        pass

    def add_to_following(self, following: NamedUser) -> None:
        """
        :calls: `PUT /user/following/{username} <http://docs.github.com/en/rest/reference/users#followers>`_
        """
        pass

    def add_to_starred(self, starred: Repository) -> None:
        """
        :calls: `PUT /user/starred/{owner}/{repo} <http://docs.github.com/en/rest/reference/activity#starring>`_
        """
        pass

    def add_to_subscriptions(self, subscription: Repository) -> None:
        """
        :calls: `PUT /user/subscriptions/{owner}/{repo} <http://docs.github.com/en/rest/reference/activity#watching>`_
        """
        pass

    def add_to_watched(self, watched: Repository) -> None:
        """
        :calls: `PUT /repos/{owner}/{repo}/subscription <http://docs.github.com/en/rest/reference/activity#watching>`_
        """
        pass

    def create_authorization(self, scopes: Opt[list[str]]=NotSet, note: Opt[str]=NotSet, note_url: Opt[str]=NotSet, client_id: Opt[str]=NotSet, client_secret: Opt[str]=NotSet, onetime_password: str | None=None) -> Authorization:
        """
        :calls: `POST /authorizations <https://docs.github.com/en/developers/apps/authorizing-oauth-apps>`_
        """
        pass

    @staticmethod
    def create_fork(repo: Repository, name: Opt[str]=NotSet, default_branch_only: Opt[bool]=NotSet) -> Repository:
        """
        :calls: `POST /repos/{owner}/{repo}/forks <http://docs.github.com/en/rest/reference/repos#forks>`_
        """
        pass

    def create_repo_from_template(self, name: str, repo: Repository, description: Opt[str]=NotSet, include_all_branches: Opt[bool]=NotSet, private: Opt[bool]=NotSet) -> Repository:
        """
        :calls: `POST /repos/{template_owner}/{template_repo}/generate <https://docs.github.com/en/rest/reference/repos#create-a-repository-using-a-template>`_
        """
        pass

    def create_gist(self, public: bool, files: dict[str, InputFileContent], description: Opt[str]=NotSet) -> Gist:
        """
        :calls: `POST /gists <http://docs.github.com/en/rest/reference/gists>`_
        """
        pass

    def create_key(self, title: str, key: str) -> UserKey:
        """
        :calls: `POST /user/keys <http://docs.github.com/en/rest/reference/users#git-ssh-keys>`_
        :param title: string
        :param key: string
        :rtype: :class:`github.UserKey.UserKey`
        """
        pass

    def create_project(self, name: str, body: Opt[str]=NotSet) -> Project:
        """
        :calls: `POST /user/projects <https://docs.github.com/en/rest/reference/projects#create-a-user-project>`_
        :param name: string
        :param body: string
        :rtype: :class:`github.Project.Project`
        """
        pass

    def create_repo(self, name: str, description: Opt[str]=NotSet, homepage: Opt[str]=NotSet, private: Opt[bool]=NotSet, has_issues: Opt[bool]=NotSet, has_wiki: Opt[bool]=NotSet, has_downloads: Opt[bool]=NotSet, has_projects: Opt[bool]=NotSet, has_discussions: Opt[bool]=NotSet, auto_init: Opt[bool]=NotSet, license_template: Opt[str]=NotSet, gitignore_template: Opt[str]=NotSet, allow_squash_merge: Opt[bool]=NotSet, allow_merge_commit: Opt[bool]=NotSet, allow_rebase_merge: Opt[bool]=NotSet, delete_branch_on_merge: Opt[bool]=NotSet) -> Repository:
        """
        :calls: `POST /user/repos <http://docs.github.com/en/rest/reference/repos>`_
        """
        pass

    def edit(self, name: Opt[str]=NotSet, email: Opt[str]=NotSet, blog: Opt[str]=NotSet, company: Opt[str]=NotSet, location: Opt[str]=NotSet, hireable: Opt[bool]=NotSet, bio: Opt[str]=NotSet) -> None:
        """
        :calls: `PATCH /user <http://docs.github.com/en/rest/reference/users>`_
        """
        pass

    def get_authorization(self, id: int) -> Authorization:
        """
        :calls: `GET /authorizations/{id} <https://docs.github.com/en/developers/apps/authorizing-oauth-apps>`_
        """
        pass

    def get_authorizations(self) -> PaginatedList[Authorization]:
        """
        :calls: `GET /authorizations <https://docs.github.com/en/developers/apps/authorizing-oauth-apps>`_
        """
        pass

    def get_emails(self) -> list[EmailData]:
        """
        :calls: `GET /user/emails <http://docs.github.com/en/rest/reference/users#emails>`_
        """
        pass

    def get_events(self) -> PaginatedList[Event]:
        """
        :calls: `GET /events <http://docs.github.com/en/rest/reference/activity#events>`_
        """
        pass

    def get_followers(self) -> PaginatedList[NamedUser]:
        """
        :calls: `GET /user/followers <http://docs.github.com/en/rest/reference/users#followers>`_
        """
        pass

    def get_following(self) -> PaginatedList[NamedUser]:
        """
        :calls: `GET /user/following <http://docs.github.com/en/rest/reference/users#followers>`_
        """
        pass

    def get_gists(self, since: Opt[datetime]=NotSet) -> PaginatedList[Gist]:
        """
        :calls: `GET /gists <http://docs.github.com/en/rest/reference/gists>`_
        :param since: datetime format YYYY-MM-DDTHH:MM:SSZ
        :rtype: :class:`PaginatedList` of :class:`github.Gist.Gist`
        """
        pass

    def get_issues(self, filter: Opt[str]=NotSet, state: Opt[str]=NotSet, labels: Opt[list[Label]]=NotSet, sort: Opt[str]=NotSet, direction: Opt[str]=NotSet, since: Opt[datetime]=NotSet) -> PaginatedList[Issue]:
        """
        :calls: `GET /issues <http://docs.github.com/en/rest/reference/issues>`_
        """
        pass

    def get_user_issues(self, filter: Opt[str]=NotSet, state: Opt[str]=NotSet, labels: Opt[list[Label]]=NotSet, sort: Opt[str]=NotSet, direction: Opt[str]=NotSet, since: Opt[datetime]=NotSet) -> PaginatedList[Issue]:
        """
        :calls: `GET /user/issues <http://docs.github.com/en/rest/reference/issues>`_
        """
        pass

    def get_key(self, id: int) -> UserKey:
        """
        :calls: `GET /user/keys/{key_id} <http://docs.github.com/en/rest/reference/users#git-ssh-keys>`_
        """
        pass

    def get_keys(self) -> PaginatedList[UserKey]:
        """
        :calls: `GET /user/keys <http://docs.github.com/en/rest/reference/users#git-ssh-keys>`_
        """
        pass

    def get_notification(self, id: str) -> Notification:
        """
        :calls: `GET /notifications/threads/{thread_id} <http://docs.github.com/en/rest/reference/activity#notifications>`_
        """
        pass

    def get_notifications(self, all: Opt[bool]=NotSet, participating: Opt[bool]=NotSet, since: Opt[datetime]=NotSet, before: Opt[datetime]=NotSet) -> PaginatedList[Notification]:
        """
        :calls: `GET /notifications <http://docs.github.com/en/rest/reference/activity#notifications>`_
        """
        pass

    def get_organization_events(self, org: Organization) -> PaginatedList[Event]:
        """
        :calls: `GET /users/{username}/events/orgs/{org} <http://docs.github.com/en/rest/reference/activity#events>`_
        """
        pass

    def get_orgs(self) -> PaginatedList[Organization]:
        """
        :calls: `GET /user/orgs <http://docs.github.com/en/rest/reference/orgs>`_
        """
        pass

    def get_repo(self, name: str) -> Repository:
        """
        :calls: `GET /repos/{owner}/{repo} <http://docs.github.com/en/rest/reference/repos>`_
        """
        pass

    def get_repos(self, visibility: Opt[str]=NotSet, affiliation: Opt[str]=NotSet, type: Opt[str]=NotSet, sort: Opt[str]=NotSet, direction: Opt[str]=NotSet) -> PaginatedList[Repository]:
        """
        :calls: `GET /user/repos <http://docs.github.com/en/rest/reference/repos>`_
        """
        pass

    def get_starred(self) -> PaginatedList[Repository]:
        """
        :calls: `GET /user/starred <http://docs.github.com/en/rest/reference/activity#starring>`_
        """
        pass

    def get_starred_gists(self) -> PaginatedList[Gist]:
        """
        :calls: `GET /gists/starred <http://docs.github.com/en/rest/reference/gists>`_
        """
        pass

    def get_subscriptions(self) -> PaginatedList[Repository]:
        """
        :calls: `GET /user/subscriptions <http://docs.github.com/en/rest/reference/activity#watching>`_
        """
        pass

    def get_teams(self) -> PaginatedList[Team]:
        """
        :calls: `GET /user/teams <http://docs.github.com/en/rest/reference/teams>`_
        """
        pass

    def get_watched(self) -> PaginatedList[Repository]:
        """
        :calls: `GET /user/subscriptions <http://docs.github.com/en/rest/reference/activity#watching>`_
        """
        pass

    def get_installations(self) -> PaginatedList[Installation]:
        """
        :calls: `GET /user/installations <http://docs.github.com/en/rest/reference/apps>`_
        """
        pass

    def has_in_following(self, following: NamedUser) -> bool:
        """
        :calls: `GET /user/following/{username} <http://docs.github.com/en/rest/reference/users#followers>`_
        """
        pass

    def has_in_starred(self, starred: Repository) -> bool:
        """
        :calls: `GET /user/starred/{owner}/{repo} <http://docs.github.com/en/rest/reference/activity#starring>`_
        """
        pass

    def has_in_subscriptions(self, subscription: Repository) -> bool:
        """
        :calls: `GET /user/subscriptions/{owner}/{repo} <http://docs.github.com/en/rest/reference/activity#watching>`_
        """
        pass

    def has_in_watched(self, watched: Repository) -> bool:
        """
        :calls: `GET /repos/{owner}/{repo}/subscription <http://docs.github.com/en/rest/reference/activity#watching>`_
        """
        pass

    def mark_notifications_as_read(self, last_read_at: datetime | None=None) -> None:
        """
        :calls: `PUT /notifications <https://docs.github.com/en/rest/reference/activity#notifications>`_
        """
        pass

    def remove_from_emails(self, *emails: str) -> None:
        """
        :calls: `DELETE /user/emails <http://docs.github.com/en/rest/reference/users#emails>`_
        """
        pass

    def remove_from_following(self, following: NamedUser) -> None:
        """
        :calls: `DELETE /user/following/{username} <http://docs.github.com/en/rest/reference/users#followers>`_
        """
        pass

    def remove_from_starred(self, starred: Repository) -> None:
        """
        :calls: `DELETE /user/starred/{owner}/{repo} <http://docs.github.com/en/rest/reference/activity#starring>`_
        """
        pass

    def remove_from_subscriptions(self, subscription: Repository) -> None:
        """
        :calls: `DELETE /user/subscriptions/{owner}/{repo} <http://docs.github.com/en/rest/reference/activity#watching>`_
        """
        pass

    def remove_from_watched(self, watched: Repository) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/subscription <http://docs.github.com/en/rest/reference/activity#watching>`_
        """
        pass

    def accept_invitation(self, invitation: Invitation | int) -> None:
        """
        :calls: `PATCH /user/repository_invitations/{invitation_id} <https://docs.github.com/en/rest/reference/repos/invitations#>`_
        """
        pass

    def get_invitations(self) -> PaginatedList[Invitation]:
        """
        :calls: `GET /user/repository_invitations <https://docs.github.com/en/rest/reference/repos#invitations>`_
        """
        pass

    def create_migration(self, repos: list[Repository] | tuple[Repository], lock_repositories: Opt[bool]=NotSet, exclude_attachments: Opt[bool]=NotSet) -> Migration:
        """
        :calls: `POST /user/migrations <https://docs.github.com/en/rest/reference/migrations>`_
        """
        pass

    def get_migrations(self) -> PaginatedList[Migration]:
        """
        :calls: `GET /user/migrations <https://docs.github.com/en/rest/reference/migrations>`_
        """
        pass

    def get_organization_memberships(self) -> PaginatedList[Membership]:
        """
        :calls: `GET /user/memberships/orgs <https://docs.github.com/en/rest/orgs/members#list-organization-memberships-for-the-authenticated-user>`_
        """
        pass

    def get_organization_membership(self, org: str) -> Membership:
        """
        :calls: `GET /user/memberships/orgs/{org} <https://docs.github.com/en/rest/reference/orgs#get-an-organization-membership-for-the-authenticated-user>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass