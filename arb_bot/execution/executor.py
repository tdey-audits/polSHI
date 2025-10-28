"""Execution strategies for the arbitrage bot."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from arb_bot.config import TradingMode


class ExecutionBackend(Protocol):
    """Protocol for execution backends."""

    async def execute(self, instruction: "ExecutionInstruction") -> str:
        """Execute the provided instruction and return an execution id."""


@dataclass
class ExecutionInstruction:
    """Describes an execution request."""

    market_id: str
    exchange: str
    quantity: float
    price: float
    mode: TradingMode


class PaperExecutionBackend:
    """Execution backend that simulates order placement."""

    async def execute(self, instruction: ExecutionInstruction) -> str:
        return f"paper:{instruction.exchange}:{instruction.market_id}"


class LiveExecutionBackend:
    """Execution backend that proxies requests to live exchanges."""

    async def execute(self, instruction: ExecutionInstruction) -> str:
        # TODO: Implement live execution via exchange clients.
        return f"live:{instruction.exchange}:{instruction.market_id}"
