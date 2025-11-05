"""
Customised HTTP exceptions for the API.
"""

from fastapi import HTTPException, status

__all__ = ["authentication_failed", "permission_denied", "not_found"]

authentication_failed = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Authentication failed.",
)

permission_denied = HTTPException(
    status_code=status.HTTP_403_FORBIDDEN,
    detail="You are not allowed to perform this action.",
)

not_found = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="The requested resource does not exist or you do not have permission to use it.",
)
