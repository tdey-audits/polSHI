"""Risk management primitives."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class RiskLimits:
    """Defines global risk limits for the arbitrage bot."""

    max_position: float
    max_notional: float
    max_daily_loss: float


class RiskManager:
    """Simple risk manager performing limit checks."""

    def __init__(self, limits: RiskLimits) -> None:
        self.limits = limits

    def check_position(self, position_size: float) -> bool:
        return position_size <= self.limits.max_position

    def check_notional(self, notional: float) -> bool:
        return notional <= self.limits.max_notional

    def check_loss(self, loss: float) -> bool:
        return loss <= self.limits.max_daily_loss
