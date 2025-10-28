"""Smoke tests to verify basic package functionality."""

import pytest
from typer.testing import CliRunner

from arb_bot import __version__
from arb_bot.cli import app


@pytest.fixture()
def cli_runner() -> CliRunner:
    return CliRunner()


class TestImports:
    """Tests that the package imports correctly."""

    def test_package_version(self):
        assert __version__ == "0.1.0"

    def test_import_config(self):
        from arb_bot.config import Settings, get_settings

        assert Settings is not None
        assert get_settings is not None

    def test_import_exchanges(self):
        from arb_bot.exchanges import ExchangeClient, KalshiClient, PolymarketClient

        assert ExchangeClient is not None
        assert KalshiClient is not None
        assert PolymarketClient is not None

    def test_import_data(self):
        from arb_bot.data import Market, Position

        assert Market is not None
        assert Position is not None


class TestCLI:
    """Tests for the CLI interface."""

    def test_cli_help(self, cli_runner: CliRunner):
        result = cli_runner.invoke(app, ["--help"])
        assert result.exit_code == 0
        assert "Arbitrage bot command line interface" in result.stdout

    def test_cli_run_help(self, cli_runner: CliRunner):
        result = cli_runner.invoke(app, ["run", "--help"])
        assert result.exit_code == 0
        assert "Run the main arbitrage loop" in result.stdout

    def test_cli_fetch_help(self, cli_runner: CliRunner):
        result = cli_runner.invoke(app, ["fetch", "--help"])
        assert result.exit_code == 0
        assert "Fetch markets" in result.stdout

    def test_cli_match_help(self, cli_runner: CliRunner):
        result = cli_runner.invoke(app, ["match", "--help"])
        assert result.exit_code == 0
        assert "Run the market matching engine" in result.stdout

    def test_cli_execute_help(self, cli_runner: CliRunner):
        result = cli_runner.invoke(app, ["execute", "--help"])
        assert result.exit_code == 0
        assert "Execute pending trades" in result.stdout

    def test_cli_paper_help(self, cli_runner: CliRunner):
        result = cli_runner.invoke(app, ["paper", "--help"])
        assert result.exit_code == 0
        assert "Run the bot in paper trading mode" in result.stdout
