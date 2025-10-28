"""Database models for the arbitrage bot."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Market:
    """Representation of a prediction market."""

    id: str
    exchange: str
    outcome_yes_price: float
    outcome_no_price: float
    last_updated: datetime


@dataclass
class Position:
    """Tracked position within a market."""

    market_id: str
    exchange: str
    size: float
    average_price: float
    opened_at: datetime
    closed_at: Optional[datetime] = None
