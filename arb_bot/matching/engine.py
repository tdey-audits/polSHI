"""Market matching engine for identifying cross-exchange opportunities."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List

from arb_bot.data.models import Market


@dataclass
class MatchCandidate:
    """Represents a potential arbitrage match between two markets."""

    base_market: Market
    quote_market: Market
    spread: float


class MatchingEngine:
    """Naive matching engine to surface potential arbitrage opportunities."""

    def find_matches(self, markets: Iterable[Market]) -> List[MatchCandidate]:
        market_list = list(markets)
        matches: List[MatchCandidate] = []
        for i, base in enumerate(market_list):
            for quote in market_list[i + 1 :]:
                spread = base.outcome_yes_price - quote.outcome_yes_price
                matches.append(MatchCandidate(base_market=base, quote_market=quote, spread=spread))
        return matches
