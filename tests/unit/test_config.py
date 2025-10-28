"""Unit tests for configuration loading."""

from pathlib import Path

from arb_bot.config import Settings


def test_settings_load_from_env_file(tmp_path: Path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text(
        "\n".join(
            [
                "ARB_BOT_KALSHI_API_KEY=test-key",
                "ARB_BOT_KALSHI_API_SECRET=test-secret",
                "ARB_BOT_POLYMARKET_WALLET_ADDRESS=0xabc",
                "ARB_BOT_POLYMARKET_WALLET_PRIVATE_KEY=priv",
                "ARB_BOT_DATABASE__POSTGRES_DSN=postgresql://user:pass@localhost:5432/arb",
                "ARB_BOT_DATABASE__REDIS_DSN=redis://localhost:6379/0",
                "ARB_BOT_ENABLE_KALSHI=false",
                "ARB_BOT_ENABLE_POLYMARKET=true",
                "ARB_BOT_TRADING_MODE=live",
                "ARB_BOT_BOT_ROLE=executor",
            ]
        ),
        encoding="utf-8",
    )

    settings = Settings(_env_file=env_file)

    assert settings.kalshi_api_key == "test-key"
    assert settings.kalshi_api_secret == "test-secret"
    assert settings.polymarket_wallet_address == "0xabc"
    assert settings.polymarket_wallet_private_key == "priv"
    assert settings.postgres_dsn == "postgresql://user:pass@localhost:5432/arb"
    assert settings.redis_dsn == "redis://localhost:6379/0"
    assert settings.enable_kalshi is False
    assert settings.enable_polymarket is True
    assert settings.trading_mode == "live"
    assert settings.bot_role == "executor"
