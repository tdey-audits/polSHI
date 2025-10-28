"""Application configuration powered by Pydantic Settings."""

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

TradingMode = Literal["paper", "live"]
BotRole = Literal["collector", "matcher", "executor"]


class Settings(BaseSettings):
    """Central application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="ARB_BOT_",
        env_nested_delimiter="__",
        case_sensitive=False,
        validate_assignment=True,
    )

    # Kalshi configuration
    kalshi_api_base: str = Field(
        default="https://trading-api.kalshi.com/v2",
        description="Base URL for Kalshi API calls.",
    )
    kalshi_api_key: str = Field(..., description="API key for Kalshi authentication.")
    kalshi_api_secret: str = Field(..., description="API secret for Kalshi authentication.")
    kalshi_fee_on_winnings: float = Field(
        default=0.07,
        ge=0,
        le=1,
        description="Fee percentage applied to Kalshi winnings (e.g. 0.07 = 7%).",
    )

    # Polymarket configuration
    polymarket_api_base: str = Field(
        default="https://api.polymarket.com",
        description="Base URL for Polymarket API calls.",
    )
    polymarket_wallet_address: str = Field(
        ...,
        description="Public address of the Polymarket trading wallet.",
    )
    polymarket_wallet_private_key: str = Field(
        ...,
        description="Private key for the Polymarket trading wallet.",
    )
    polymarket_gas_estimate_gwei: float = Field(
        default=25.0,
        ge=0,
        description="Estimated gas price in Gwei for Polymarket transactions.",
    )

    # Data storage
    postgres_dsn: str = Field(
        ...,
        description="Database connection string for Postgres.",
        alias="database__postgres_dsn",
    )
    redis_dsn: str = Field(
        ...,
        description="Connection URI for Redis.",
        alias="database__redis_dsn",
    )

    # Feature toggles
    trading_mode: TradingMode = Field(
        default="paper",
        description="Default trading mode to run in (paper or live).",
    )
    enable_kalshi: bool = Field(
        default=True,
        description="Toggle Kalshi exchange integration on/off.",
    )
    enable_polymarket: bool = Field(
        default=True,
        description="Toggle Polymarket exchange integration on/off.",
    )

    # Runtime role
    bot_role: BotRole = Field(
        default="collector",
        description="Role for the bot when running in distributed environments.",
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached instance of application settings."""

    return Settings()