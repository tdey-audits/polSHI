"""Shared test configuration and fixtures."""

import pytest


@pytest.fixture(autouse=True)
def setup_test_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Set up environment variables required for config loading."""
    monkeypatch.setenv("ARB_BOT_KALSHI_API_KEY", "test-key")
    monkeypatch.setenv("ARB_BOT_KALSHI_API_SECRET", "test-secret")
    monkeypatch.setenv("ARB_BOT_POLYMARKET_WALLET_ADDRESS", "0xabc")
    monkeypatch.setenv("ARB_BOT_POLYMARKET_WALLET_PRIVATE_KEY", "private")
    monkeypatch.setenv("ARB_BOT_DATABASE__POSTGRES_DSN", "postgresql://user:pass@localhost:5432/arb")
    monkeypatch.setenv("ARB_BOT_DATABASE__REDIS_DSN", "redis://localhost:6379/0")
