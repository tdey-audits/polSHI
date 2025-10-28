"""Metrics utilities for monitoring the arbitrage bot."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass
class Metric:
    """Simple metric representation."""

    name: str
    value: float
    labels: Dict[str, str]


class MetricsCollector:
    """Collects metrics for export to external systems."""

    def __init__(self) -> None:
        self._metrics: Dict[str, Metric] = {}

    def observe(self, metric: Metric) -> None:
        self._metrics[metric.name] = metric

    def export(self) -> Dict[str, Metric]:
        return dict(self._metrics)
