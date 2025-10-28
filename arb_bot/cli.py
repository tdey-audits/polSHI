"""Command line interface for the arbitrage bot."""

from __future__ import annotations

from typing import Optional

import typer
from pydantic import ValidationError

from arb_bot.config import BotRole, TradingMode, Settings, get_settings

app = typer.Typer(help="Arbitrage bot command line interface")


def _require_settings(ctx: typer.Context) -> Settings:
    settings: Optional[Settings] = ctx.obj.get("settings") if ctx.obj else None
    if settings is None:
        typer.echo(
            "Configuration could not be loaded. Ensure environment variables or a .env file are provided.",
            err=True,
        )
        raise typer.Exit(1)
    return settings


def _print_startup_info(
    role: BotRole, trading_mode: TradingMode, settings: Optional[Settings]
) -> None:
    if settings is None:
        typer.echo(
            "Starting arbitrage bot with role='{}' trading_mode='{}' (configuration not loaded)".format(
                role,
                trading_mode,
            )
        )
        return

    typer.echo(
        "Starting arbitrage bot with role='{}' trading_mode='{}' (Kalshi enabled: {} | Polymarket enabled: {})".format(
            role,
            trading_mode,
            settings.enable_kalshi,
            settings.enable_polymarket,
        )
    )


@app.callback()
def main(
    ctx: typer.Context,
    role: BotRole = typer.Option(
        "collector",
        "--role",
        "-r",
        case_sensitive=False,
        help="Role to assume when running the arbitrage bot.",
    ),
    trading_mode: TradingMode = typer.Option(
        "paper",
        "--trading-mode",
        "-m",
        case_sensitive=False,
        help="Trading mode to run the bot in (paper or live).",
    ),
) -> None:
    """CLI entry point storing settings in context."""

    try:
        settings = get_settings()
    except ValidationError as exc:
        if ctx.resilient_parsing:
            settings = None
        else:
            typer.echo(f"Configuration error: {exc}", err=True)
            raise typer.Exit(1) from exc

    ctx.obj = {
        "settings": settings,
        "role": role,
        "trading_mode": trading_mode,
    }


@app.command()
def run(
    ctx: typer.Context,
    once: bool = typer.Option(
        False,
        "--once",
        help="Run the full arbitrage loop a single time instead of continuously.",
    ),
) -> None:
    """Run the main arbitrage loop."""

    settings = _require_settings(ctx)
    role: BotRole = ctx.obj["role"]
    trading_mode: TradingMode = ctx.obj["trading_mode"]
    _print_startup_info(role=role, trading_mode=trading_mode, settings=settings)
    message = "Executing arbitrage strategy (once)." if once else "Executing arbitrage strategy (continuous)."
    typer.echo(message)


@app.command()
def fetch(ctx: typer.Context) -> None:
    """Fetch markets from all enabled exchanges."""

    settings = _require_settings(ctx)
    _print_startup_info(role=ctx.obj["role"], trading_mode=ctx.obj["trading_mode"], settings=settings)
    enabled = []
    if settings.enable_kalshi:
        enabled.append("Kalshi")
    if settings.enable_polymarket:
        enabled.append("Polymarket")
    typer.echo(f"Fetching markets from: {', '.join(enabled) if enabled else 'None'}")


@app.command()
def match(ctx: typer.Context) -> None:
    """Run the market matching engine to find opportunities."""

    settings = _require_settings(ctx)
    _print_startup_info(role=ctx.obj["role"], trading_mode=ctx.obj["trading_mode"], settings=settings)
    typer.echo("Matching markets and identifying spreads.")


@app.command()
def execute(
    ctx: typer.Context,
    exchange: Optional[str] = typer.Option(None, help="Execute orders on a specific exchange."),
) -> None:
    """Execute pending trades on the specified exchange."""

    settings = _require_settings(ctx)
    _print_startup_info(role=ctx.obj["role"], trading_mode=ctx.obj["trading_mode"], settings=settings)
    target = exchange or "all enabled exchanges"
    typer.echo(f"Executing trades for {target}.")


@app.command()
def paper(ctx: typer.Context) -> None:
    """Run the bot in paper trading mode regardless of configuration."""

    settings = _require_settings(ctx)
    ctx.obj["trading_mode"] = "paper"
    _print_startup_info(role=ctx.obj["role"], trading_mode="paper", settings=settings)
    typer.echo("Running paper trading simulation.")


def cli() -> None:
    """Entry point used by console scripts."""

    app()


if __name__ == "__main__":
    cli()
