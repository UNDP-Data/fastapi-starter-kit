"""
Dependencies for authentication flows.
"""

from typing import Annotated

from fastapi import Depends, Security
from fastapi.security import APIKeyHeader

from . import exceptions
from .config import Settings
from .dependencies import get_settings

__all__ = ["authenticate"]

api_key_header = APIKeyHeader(
    name="X-API-Key",
    description="The API key to access the application.",
    auto_error=True,
)


async def authenticate(
    api_key: Annotated[str, Security(api_key_header)],
    settings: Annotated[Settings, Depends(get_settings)],
) -> bool:
    """
    Authenticate a request by checking if the API key in the header matches the actual key.

    This function is used for all paths using dependency injection.

    Parameters
    ----------
    api_key : str
        An API key provided by the user in the request header.
    settings : Settings
        Application settings.

    Returns
    -------
    bool
        True if the authentication was successful.
    """
    if api_key != settings.api_key:
        raise exceptions.authentication_failed
    return True
