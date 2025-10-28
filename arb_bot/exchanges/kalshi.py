"""Kalshi exchange client implementation."""

from typing import Any, Dict

import httpx

from arb_bot.exchanges.base import ExchangeClient


class KalshiClient(ExchangeClient):
    """Client for interacting with the Kalshi prediction market API."""

    name = "kalshi"

    def __init__(self, api_base: str, api_key: str, api_secret: str):
        self.api_base = api_base
        self.api_key = api_key
        self.api_secret = api_secret
        self.client = httpx.AsyncClient(base_url=api_base)

    async def fetch_markets(self) -> Dict[str, Any]:
        """Fetch available markets from Kalshi."""
        response = await self.client.get("/markets")
        response.raise_for_status()
        return response.json()

    async def place_order(self, market_id: str, quantity: float, price: float) -> str:
        """Place an order on Kalshi."""
        payload = {
            "market_id": market_id,
            "quantity": quantity,
            "price": price,
        }
        response = await self.client.post("/orders", json=payload)
        response.raise_for_status()
        return response.json()["order_id"]

    async def close(self):
        """Close the HTTP client."""
        await self.client.aclose()
