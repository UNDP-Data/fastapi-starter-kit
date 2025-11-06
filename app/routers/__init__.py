"""
Routers for modularising complex applications.
"""

from .users import router as users_router

ALL = [
    users_router,
]
