from __future__ import annotations
import json
import logging
from datetime import datetime, timezone
from logging import Logger
from types import TracebackType
from typing import Any
from requests import Response
from requests.models import CaseInsensitiveDict
from requests.utils import get_encoding_from_headers
from typing_extensions import Self
from urllib3 import Retry
from urllib3.connectionpool import ConnectionPool
from urllib3.exceptions import MaxRetryError
from urllib3.response import HTTPResponse
from github.GithubException import GithubException
from github.Requester import Requester
DEFAULT_SECONDARY_RATE_WAIT: int = 60

class GithubRetry(Retry):
    """
    A Github-specific implementation of `urllib3.Retry`

    This retries 403 responses if they are retry-able. Github requests are retry-able when
    the response provides a `"Retry-After"` header, or the content indicates a rate limit error.

    By default, response codes 403, and 500 up to 599 are retried. This can be configured
    via the `status_forcelist` argument.

    By default, all methods defined in `Retry.DEFAULT_ALLOWED_METHODS` are retried, plus GET and POST.
    This can be configured via the `allowed_methods` argument.

    """
    __logger: Logger | None = None
    __datetime = datetime

    def __init__(self, secondary_rate_wait: float=DEFAULT_SECONDARY_RATE_WAIT, **kwargs: Any) -> None:
        """
        :param secondary_rate_wait: seconds to wait before retrying secondary rate limit errors
        :param kwargs: see urllib3.Retry for more arguments
        """
        self.secondary_rate_wait = secondary_rate_wait
        kwargs['status_forcelist'] = kwargs.get('status_forcelist', list(range(500, 600))) + [403]
        kwargs['allowed_methods'] = kwargs.get('allowed_methods', Retry.DEFAULT_ALLOWED_METHODS.union({'GET', 'POST'}))
        super().__init__(**kwargs)

    def new(self, **kw: Any) -> Self:
        pass

    def increment(self, method: str | None=None, url: str | None=None, response: HTTPResponse | None=None, error: Exception | None=None, _pool: ConnectionPool | None=None, _stacktrace: TracebackType | None=None) -> Retry:
        pass

    @staticmethod
    def get_content(resp: HTTPResponse, url: str) -> bytes:
        pass

    def __log(self, level: int, message: str, **kwargs: Any) -> None:
        pass