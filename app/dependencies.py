"""
Functions used for dependency injection.
"""

from functools import lru_cache

from .config import Settings

__all__ = ["get_settings"]


@lru_cache
def get_settings():
    """
    Get settings object.

    Returns
    -------
    Settings
        Application settings.
    """
    return Settings()
