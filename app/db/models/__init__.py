"""Register models."""

from app.db.base import Base

from app.db.models.movie import Movie
from app.db.models.user import User

__all__ = ["Base", "Movie", "User"]

