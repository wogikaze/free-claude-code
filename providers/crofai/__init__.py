"""CrofAI provider package."""

from providers.defaults import CROFAI_DEFAULT_BASE

from .client import CrofAIProvider

__all__ = ["CROFAI_DEFAULT_BASE", "CrofAIProvider"]
