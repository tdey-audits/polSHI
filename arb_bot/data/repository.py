"""Repository interfaces for database access."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable

from arb_bot.data.models import Market, Position


class MarketRepository(ABC):
    """Abstract repository for market data."""

    @abstractmethod
    def upsert_markets(self, markets: Iterable[Market]) -> None:
        """Insert or update the supplied markets."""

    @abstractmethod
    def list_markets(self) -> Iterable[Market]:
        """Return all markets stored in the repository."""


class PositionRepository(ABC):
    """Abstract repository for position data."""

    @abstractmethod
    def upsert_position(self, position: Position) -> None:
        """Insert or update a position entry."""

    @abstractmethod
    def list_positions(self) -> Iterable[Position]:
        """Return all tracked positions."""