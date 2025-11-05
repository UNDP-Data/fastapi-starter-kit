"""
Application configuration, such as global settings, secrets and options.
"""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = ["Settings"]


class Settings(BaseSettings):
    """
    Global application settings.
    """

    model_config = SettingsConfigDict(env_file=".env")

    api_key: str = Field(
        min_length=16,
        description="API key used to authenticate requests",
    )
