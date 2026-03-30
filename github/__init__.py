"""
The primary class you will instantiate is :class:`github.MainClass.Github`. From its ``get_``, ``create_`` methods, you
will obtain instances of all Github objects like :class:`github.NamedUser.NamedUser` or
:class:`github.Repository.Repository`.

All classes inherit from :class:`github.GithubObject.GithubObject`.

"""
import logging
from . import Auth
from .AppAuthentication import AppAuthentication
from .GithubException import BadAttributeException, BadCredentialsException, BadUserAgentException, GithubException, IncompletableObject, RateLimitExceededException, TwoFactorException, UnknownObjectException
from .GithubIntegration import GithubIntegration
from .GithubRetry import GithubRetry
from .InputFileContent import InputFileContent
from .InputGitAuthor import InputGitAuthor
from .InputGitTreeElement import InputGitTreeElement
from .MainClass import Github
logger = logging.getLogger('github')
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler())

def set_log_level(level: int) -> None:
    """
    Set the log level of the github logger, e.g. set_log_level(logging.WARNING) :param level: log level.
    """
    pass

def enable_console_debug_logging() -> None:
    """
    This function sets up a very simple logging configuration (log everything on standard output) that is useful for
    troubleshooting.
    """
    pass
__all__ = ['Auth', 'AppAuthentication', 'BadAttributeException', 'BadCredentialsException', 'BadUserAgentException', 'enable_console_debug_logging', 'Github', 'GithubException', 'GithubIntegration', 'GithubRetry', 'IncompletableObject', 'InputFileContent', 'InputGitAuthor', 'InputGitTreeElement', 'RateLimitExceededException', 'TwoFactorException', 'UnknownObjectException']