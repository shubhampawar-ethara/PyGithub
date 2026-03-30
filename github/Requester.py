from __future__ import annotations
import io
import json
import logging
import mimetypes
import os
import re
import threading
import time
import urllib
import urllib.parse
from collections import deque
from collections.abc import Callable, ItemsView, Iterator
from datetime import datetime, timezone
from io import IOBase
from typing import TYPE_CHECKING, Any, BinaryIO, Deque, Generic, TypeVar
import requests
import requests.adapters
from urllib3 import Retry
import github.Consts as Consts
import github.GithubException
import github.GithubException as GithubException
from github.GithubObject import Opt, as_rest_api_attributes, is_undefined
if TYPE_CHECKING:
    from .AppAuthentication import AppAuthentication
    from .Auth import Auth
    from .GithubObject import GithubObject
    from .InstallationAuthorization import InstallationAuthorization
T = TypeVar('T')
T_gh = TypeVar('T_gh', bound='GithubObject')
ACCESS_TOKEN_REFRESH_THRESHOLD_SECONDS = 20

class RequestsResponse:

    def __init__(self, r: requests.Response):
        self.status = r.status_code
        self.headers = r.headers
        self.response = r

    def getheaders(self) -> ItemsView[str, str]:
        pass

    def read(self) -> str:
        pass

    def iter_content(self, chunk_size: int | None=1) -> Iterator:
        pass

    def raise_for_status(self) -> None:
        pass

class HTTPSRequestsConnectionClass:
    retry: int | Retry

    def __init__(self, host: str, port: int | None=None, strict: bool=False, timeout: int | None=None, retry: int | Retry | None=None, pool_size: int | None=None, **kwargs: Any) -> None:
        self.port = port if port else 443
        self.host = host
        self.protocol = 'https'
        self.timeout = timeout
        self.verify = kwargs.get('verify', True)
        self.session = requests.Session()
        self.session.auth = Requester.noopAuth
        if retry is None:
            self.retry = requests.adapters.DEFAULT_RETRIES
        else:
            self.retry = retry
        if pool_size is None:
            self.pool_size = requests.adapters.DEFAULT_POOLSIZE
        else:
            self.pool_size = pool_size
        self.adapter = requests.adapters.HTTPAdapter(max_retries=self.retry, pool_connections=self.pool_size, pool_maxsize=self.pool_size)
        self.session.mount('https://', self.adapter)

    def request(self, verb: str, url: str, input: str | io.BufferedReader | None, headers: dict[str, str], stream: bool=False) -> None:
        pass

    def getresponse(self) -> RequestsResponse:
        pass

    def close(self) -> None:
        pass

class HTTPRequestsConnectionClass:

    def __init__(self, host: str, port: int | None=None, strict: bool=False, timeout: int | None=None, retry: int | Retry | None=None, pool_size: int | None=None, **kwargs: Any):
        self.port = port if port else 80
        self.host = host
        self.protocol = 'http'
        self.timeout = timeout
        self.verify = kwargs.get('verify', True)
        self.session = requests.Session()
        self.session.auth = Requester.noopAuth
        if retry is None:
            self.retry = requests.adapters.DEFAULT_RETRIES
        else:
            self.retry = retry
        if pool_size is None:
            self.pool_size = requests.adapters.DEFAULT_POOLSIZE
        else:
            self.pool_size = pool_size
        self.adapter = requests.adapters.HTTPAdapter(max_retries=self.retry, pool_connections=self.pool_size, pool_maxsize=self.pool_size)
        self.session.mount('http://', self.adapter)

    def request(self, verb: str, url: str, input: None, headers: dict[str, str], stream: bool=False) -> None:
        pass

    def getresponse(self) -> RequestsResponse:
        pass

    def close(self) -> None:
        pass

class Requester:
    __installation_authorization: InstallationAuthorization | None
    __app_auth: AppAuthentication | None
    __httpConnectionClass = HTTPRequestsConnectionClass
    __httpsConnectionClass = HTTPSRequestsConnectionClass
    __persist = True
    __logger: logging.Logger | None = None
    _frameBuffer: list[Any]

    @staticmethod
    def noopAuth(request: requests.models.PreparedRequest) -> requests.models.PreparedRequest:
        pass

    @classmethod
    def injectConnectionClasses(cls, httpConnectionClass: type[HTTPRequestsConnectionClass], httpsConnectionClass: type[HTTPSRequestsConnectionClass]) -> None:
        pass

    @classmethod
    def resetConnectionClasses(cls) -> None:
        pass

    @classmethod
    def injectLogger(cls, logger: logging.Logger) -> None:
        pass

    @classmethod
    def resetLogger(cls) -> None:
        pass

    @classmethod
    def setDebugFlag(cls, flag: bool) -> None:
        pass

    @classmethod
    def setOnCheckMe(cls, onCheckMe: Callable) -> None:
        pass
    DEBUG_FLAG = False
    DEBUG_FRAME_BUFFER_SIZE = 1024
    DEBUG_HEADER_KEY = 'DEBUG_FRAME'
    ON_CHECK_ME: Callable | None = None

    def NEW_DEBUG_FRAME(self, requestHeader: dict[str, str]) -> None:
        """
        Initialize a debug frame with requestHeader
        Frame count is updated and will be attached to respond header
        The structure of a frame: [requestHeader, statusCode, responseHeader, raw_data]
        Some of them may be None
        """
        pass

    def DEBUG_ON_RESPONSE(self, statusCode: int, responseHeader: dict[str, str | int], data: str) -> None:
        """
        Update current frame with response Current frame index will be attached to responseHeader.
        """
        pass

    def check_me(self, obj: GithubObject) -> None:
        pass

    def _initializeDebugFeature(self) -> None:
        pass
    _frameCount: int
    __connectionClass: type[HTTPRequestsConnectionClass] | type[HTTPSRequestsConnectionClass]
    __hostname: str
    __authorizationHeader: str | None
    __seconds_between_requests: float | None
    __seconds_between_writes: float | None

    def __init__(self, auth: Auth | None, base_url: str, timeout: int, user_agent: str, per_page: int, verify: bool | str, retry: int | Retry | None, pool_size: int | None, seconds_between_requests: float | None=None, seconds_between_writes: float | None=None, lazy: bool=False):
        self._initializeDebugFeature()
        self.__auth = auth
        self.__base_url = base_url
        o = urllib.parse.urlparse(base_url)
        self.__graphql_prefix = self.get_graphql_prefix(o.path)
        self.__graphql_url = urllib.parse.urlunparse(o._replace(path=self.__graphql_prefix))
        self.__hostname = o.hostname
        if base_url == Consts.DEFAULT_BASE_URL:
            self.__domains = ['github.com', 'githubusercontent.com']
        else:
            self.__domains = list({o.hostname, o.hostname.removeprefix('api.')})
        self.__port = o.port
        self.__prefix = o.path
        self.__timeout = timeout
        self.__retry = retry
        self.__pool_size = pool_size
        self.__seconds_between_requests = seconds_between_requests
        self.__seconds_between_writes = seconds_between_writes
        self.__last_requests: dict[str, float] = dict()
        self.__scheme = o.scheme
        if o.scheme == 'https':
            self.__connectionClass = self.__httpsConnectionClass
        elif o.scheme == 'http':
            self.__connectionClass = self.__httpConnectionClass
        else:
            assert False, 'Unknown URL scheme'
        self.__connection: HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass | None = None
        self.__connection_lock = threading.Lock()
        self.__custom_connections: Deque[HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass] = deque()
        self.rate_limiting = (-1, -1)
        self.rate_limiting_resettime = 0
        self.FIX_REPO_GET_GIT_REF = True
        assert isinstance(per_page, int) and per_page > 0, per_page
        self.per_page = per_page
        self.oauth_scopes = None
        assert user_agent is not None, 'github now requires a user-agent. See https://docs.github.com/en/rest/overview/resources-in-the-rest-api#user-agent-required'
        self.__userAgent = user_agent
        self.__verify = verify
        self.__lazy = lazy
        self.__installation_authorization = None
        if isinstance(self.__auth, WithRequester):
            self.__auth.withRequester(self)

    def __getstate__(self) -> dict[str, Any]:
        state = self.__dict__.copy()
        del state['_Requester__connection_lock']
        del state['_Requester__connection']
        del state['_Requester__custom_connections']
        return state

    def __setstate__(self, state: dict[str, Any]) -> None:
        self.__dict__.update(state)
        self.__connection_lock = threading.Lock()
        self.__connection = None
        self.__custom_connections = deque()

    @staticmethod
    def remove_suffix(string: str, suffix: str) -> str:
        pass

    @staticmethod
    def get_graphql_prefix(path: str | None) -> str:
        pass

    @staticmethod
    def get_parameters_of_url(url: str) -> dict[str, list]:
        pass

    @staticmethod
    def add_parameters_to_url(url: str, parameters: dict[str, Any]) -> str:
        pass

    def close(self) -> None:
        """
        Close the connection to the server.
        """
        pass

    @property
    def kwargs(self) -> dict[str, Any]:
        """
        Returns arguments required to recreate this Requester with Requester.__init__, as well as with
        MainClass.__init__ and GithubIntegration.__init__.
        """
        pass

    @property
    def base_url(self) -> str:
        pass

    @property
    def graphql_url(self) -> str:
        pass

    @property
    def scheme(self) -> str:
        pass

    @property
    def hostname(self) -> str:
        pass

    @property
    def hostname_and_port(self) -> str:
        pass

    @property
    def auth(self) -> Auth | None:
        pass

    def withAuth(self, auth: Auth | None) -> Requester:
        """
        Create a new requester instance with identical configuration but the given authentication method.

        :param auth: authentication method
        :return: new Requester instance

        """
        pass

    @property
    def is_lazy(self) -> bool:
        pass

    @property
    def is_not_lazy(self) -> bool:
        pass

    def withLazy(self, lazy: Opt[bool]) -> Requester:
        """
        Create a new requester instance with identical configuration but the given lazy setting.

        :param lazy: if True, completable objects created from this instance are lazy, as well as completable objects
            created from those, and so on.
        :return: new Requester instance if is_defined(lazy) and lazy != self.is_lazy, this instance otherwise

        """
        pass

    def requestJsonAndCheck(self, verb: str, url: str, parameters: dict[str, Any] | None=None, headers: dict[str, str] | None=None, input: Any | None=None, follow_302_redirect: bool=False) -> tuple[dict[str, Any], Any]:
        """
        Send a request with JSON body.

        :param input: request body, serialized to JSON if specified

        :return: ``(headers: dict, JSON Response: Any)``
        :raises: :class:`GithubException` for error status codes

        """
        pass

    def requestMultipartAndCheck(self, verb: str, url: str, parameters: dict[str, Any] | None=None, headers: dict[str, Any] | None=None, input: dict[str, str] | None=None) -> tuple[dict[str, Any], dict[str, Any] | None]:
        """
        Send a request with multi-part-encoded body.

        :param input: request body, will be multi-part encoded if specified

        :return: ``(headers: dict, JSON Response: Any)``
        :raises: :class:`GithubException` for error status codes

        """
        pass

    def requestBlobAndCheck(self, verb: str, url: str, parameters: dict[str, str] | None=None, headers: dict[str, str] | None=None, input: str | None=None, cnx: HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass | None=None) -> tuple[dict[str, Any], dict[str, Any]]:
        """
        Send a request with a file for the body.

        :param input: path to a file to use for the request body

        :return: ``(headers: dict, JSON Response: Any)``
        :raises: :class:`GithubException` for error status codes

        """
        pass

    @classmethod
    def paths_of_dict(cls, d: dict) -> dict:
        pass

    def data_as_class(self, headers: dict[str, Any], data: dict[str, Any], data_path: list[str], klass: type[T_gh]) -> T_gh:
        pass

    def graphql_query(self, query: str, variables: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        """
        Queries the GraphQL API.

        :param query: GraphQL query
        :param variables: GraphQL variables
        :return: ``(headers: dict, JSON Response: dict)``
        :raises: :class:`GithubException` for error status codes

        """
        pass

    def graphql_query_class(self, query: str, variables: dict[str, Any], data_path: list[str], klass: type[T_gh]) -> T_gh:
        """
        Queries the GraphQL API, extracts data from a given path, populates and returns a PyGithub class instance.

        Uses :func:`graphql_query` to query the GraphQL API.

        :param query: GraphQL query
        :param data_path: GraphQL path in the response to extract the properties for the class to return
        :param klass: PyGithub class
        :return: PyGithub class instance
        :raises: :class:`GithubException` for error status codes

        """
        pass

    def graphql_node(self, node_id: str, output_schema: str, node_type: str) -> tuple[dict[str, Any], dict[str, Any]]:
        """
        Fetches a GraphQL node by id in the give schema.

        This sends the following GraphQL request::

            query Q($id. ID!) {
              node(id: $id) {
                __typename
                ... on <node_type> {
                  <output_schema>
                }
              }
            }

        :param node_id: GraphQL node id
        :param output_schema: The schema of the retrieved properties of the node, without enclosing curly brackets
        :param node_type: The GraphQL node type
        :return: ``(headers: dict, JSON Response: dict)``
        :raises: :class:`GithubException` for error status codes

        """
        pass

    def graphql_node_class(self, node_id: str, output_schema: str, klass: type[T_gh], node_type: str | None=None) -> T_gh:
        """
        Fetches a GraphQL node by id in the give schema, and returns a PyGithub instance of the given class populated
        with the retrieved properties.

        Uses :func:`graph_node` to retrieve the GraphQl node.

        :param node_id: GraphQL node id
        :param output_schema: The schema of the retrieved properties of the node, without enclosing curly brackets
        :param klass: PyGithub class
        :param node_type: Optional GraphQL node type, defaults to the name of the PyGithub class
        :return: PyGithub class instance
        :raises: :class:`GithubException` for error status codes

        """
        pass

    def graphql_named_mutation(self, mutation_name: str, mutation_input: dict[str, Any], output_schema: str) -> tuple[dict[str, Any], dict[str, Any]]:
        """
        Send a GraphQL mutation to the GraphQL API.

        This sends the following GraphQL request::

            mutation Mutation($input: MutationNameInput!) {
              mutationName(input: $input) {
                <output_schema>
              }
            }

        Uses :func:`graphql_query` to send the request to the GraphQL API.

        :param mutation_name: name of the mutation
        :param mutation_input: input data for the mutation
        :param output_schema: The schema of the retrieved properties of the mutation, without enclosing curly brackets
        :return: ``(headers: dict, JSON Response: dict)``
        :raises: :class:`GithubException` for error status codes

        """
        pass

    def graphql_named_mutation_class(self, mutation_name: str, mutation_input: dict[str, Any], output_schema: str, item: str, klass: type[T_gh]) -> T_gh:
        """
        Send a GraphQL mutation to the GraphQL API, populates and returns a PyGithub class instance.

        Uses :func:`graphql_named_mutation` to send the mutation to the GraphQL API.

        :param mutation_name: name of the mutation
        :param mutation_input: input data for the mutation
        :param output_schema: The schema of the retrieved properties of the mutation, without enclosing curly brackets
        :param item: property in the response to extract the properties for the class to return
        :return: PyGithub class instance
        :raises: :class:`GithubException` for error status codes

        """
        pass

    def __check(self, status: int, responseHeaders: dict[str, Any], output: str) -> tuple[dict[str, Any], Any]:
        pass

    def __postProcess(self, verb: str, url: str, responseHeaders: dict[str, Any], data: Any) -> tuple[dict[str, Any], Any]:
        pass

    @classmethod
    def __hostnameHasDomain(cls, hostname: str, domain_or_domains: str | list[str]) -> bool:
        pass

    def __assertUrlAllowed(self, url: str) -> None:
        pass

    def __customConnection(self, url: str) -> HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass | None:
        pass

    @classmethod
    def createException(cls, status: int, headers: dict[str, Any], output: dict[str, Any]) -> GithubException.GithubException:
        pass

    @classmethod
    def isRateLimitError(cls, message: str) -> bool:
        pass

    @classmethod
    def isPrimaryRateLimitError(cls, message: str) -> bool:
        pass

    @classmethod
    def isSecondaryRateLimitError(cls, message: str) -> bool:
        pass

    def __structuredFromJson(self, data: str) -> Any:
        pass

    def getFile(self, url: str, path: str, parameters: dict[str, Any] | None=None, headers: dict[str, str] | None=None, cnx: HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass | None=None, chunk_size: int | None | None=1) -> None:
        """
        GET a file from the server and save it to the given path, which includes the filename.
        """
        pass

    def getStream(self, url: str, parameters: dict[str, Any] | None=None, headers: dict[str, str] | None=None, cnx: HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass | None=None, chunk_size: int | None | None=1) -> tuple[int, dict[str, Any], Iterator]:
        """
        GET a stream from the server.

        :returns:``(status, headers, stream_chunk_iterator)``

        """
        pass

    def requestJson(self, verb: str, url: str, parameters: dict[str, Any] | None=None, headers: dict[str, Any] | None=None, input: Any | None=None, cnx: HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass | None=None, follow_302_redirect: bool=False) -> tuple[int, dict[str, Any], str]:
        """
        Send a request with JSON input.

        :param input: request body, will be serialized as JSON
        :returns:``(status, headers, body)``

        """
        pass

    def requestMultipart(self, verb: str, url: str, parameters: dict[str, Any] | None=None, headers: dict[str, Any] | None=None, input: dict[str, str] | None=None, cnx: HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass | None=None) -> tuple[int, dict[str, Any], str]:
        """
        Send a request with multi-part encoding.

        :param input: request body, will be serialized as multipart form data
        :returns:``(status, headers, body)``

        """
        pass

    def requestBlob(self, verb: str, url: str, parameters: dict[str, str] | None=None, headers: dict[str, str] | None=None, input: str | None=None, cnx: HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass | None=None) -> tuple[int, dict[str, Any], str]:
        """
        Send a request with a file as request body.

        :param input: path to a local file to use for request body
        :returns:``(status, headers, body)``

        """
        pass

    def requestMemoryBlobAndCheck(self, verb: str, url: str, parameters: Any, headers: dict[str, Any], file_like: BinaryIO, cnx: HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass | None=None) -> tuple[dict[str, Any], Any]:
        """
        Send a request with a binary file-like for the body.

        :param file_like: file-like object to use for the request body
        :return: ``(headers: dict, JSON Response: Any)``
        :raises: :class:`GithubException` for error status codes

        """
        pass

    def __requestEncode(self, cnx: HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass | None, verb: str, url: str, parameters: dict[str, str] | None, requestHeaders: dict[str, str] | None, input: T | None, encode: Callable[[T], tuple[str, Any]], stream: bool=False, follow_302_redirect: bool=False) -> tuple[int, dict[str, Any], str | object]:
        pass

    def __requestRaw(self, cnx: HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass | None, verb: str, url: str, requestHeaders: dict[str, str], input: Any | None, stream: bool=False, follow_302_redirect: bool=False) -> tuple[int, dict[str, Any], str | object]:
        pass

    def __deferRequest(self, verb: str) -> None:
        pass

    def __recordRequestTime(self, verb: str) -> None:
        pass

    def __makeAbsoluteUrl(self, url: str) -> str:
        pass

    def __createConnection(self, hostname: str | None=None) -> HTTPRequestsConnectionClass | HTTPSRequestsConnectionClass:
        pass

    @property
    def _logger(self) -> logging.Logger:
        pass

    def __log(self, verb: str, url: str, requestHeaders: dict[str, str], input: Any | None, status: int | None, responseHeaders: dict[str, Any], output: str | object | None) -> None:
        pass

class WithRequester(Generic[T]):
    """
    Mixin class that allows to set a requester.
    """
    __requester: Requester

    def __init__(self) -> None:
        self.__requester: Requester | None = None

    @property
    def requester(self) -> Requester:
        pass

    def withRequester(self, requester: Requester) -> WithRequester[T]:
        pass