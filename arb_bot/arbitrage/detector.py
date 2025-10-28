"""Spread detection logic for the arbitrage bot."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List

from arb_bot.data.models import Market


@dataclass
class Spread:
    """Represents a pricing discrepancy between two markets."""

    buy_market: Market
    sell_market: Market
    edge: float


class SpreadDetector:
    """Detect spreads using naive price comparisons."""

    def detect(self, markets: Iterable[Market]) -> List[Spread]:
        spreads: List[Spread] = []
        market_list = list(markets)
        for left in market_list:
            for right in market_list:
                if left.id == right.id:
                    continue
                edge = right.outcome_no_price - left.outcome_yes_price
                if edge > 0:
                    spreads.append(Spread(buy_market=left, sell_market=right, edge=edge))
        return spreads
