"""Exchange client abstractions."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict


class ExchangeClient(ABC):
    """Abstract base class for exchange integrations."""

    name: str

    @abstractmethod
    async def fetch_markets(self) -> Dict[str, Any]:
        """Return available markets from the exchange."""

    @abstractmethod
    async def place_order(self, market_id: str, quantity: float, price: float) -> str:
        """Place an order on the exchange and return an order identifier."""