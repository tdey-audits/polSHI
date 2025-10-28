# Arbitrage Bot

A production-ready scaffold for an arbitrage trading bot spanning Kalshi and Polymarket exchanges. The project is organised as a Python package featuring modular components for configuration, data access, matching, execution, monitoring, risk management, and arbitrage detection. A Typer-powered CLI (`arb-bot`) acts as the primary interface for operational workflows.

## Features

- **Pydantic Settings** configuration loading from environment variables and `.env` files
- Exchange client stubs for **Kalshi** and **Polymarket**
- Structured packages for data models, matching, execution, risk, and monitoring concerns
- Typer-based CLI with role and mode selection
- Ready-to-extend repository and service abstractions

## Getting Started

### Prerequisites

- Python 3.10 or later is recommended
- `pip` or `pipenv`/`poetry` for dependency management

### Installation

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

   For development tooling and tests:

   ```bash
   pip install -e .[dev]
   ```

3. Copy the example environment file and populate real secrets/URIs:

   ```bash
   cp .env.example .env
   ```

## Configuration

Configuration is handled by [`pydantic-settings`](https://docs.pydantic.dev/latest/concepts/pydantic_settings/). Environment variables are prefixed with `ARB_BOT_` and can also be provided in a `.env` file. Key settings include:

- Kalshi API credentials and fee assumptions
- Polymarket wallet credentials and gas estimates
- Postgres and Redis DSNs
- Feature toggles for enabling paper or live trading
- Role selection for distributed workloads

Refer to `.env.example` for the full list of available settings.

## CLI Usage

After installation, the CLI is available via the `arb-bot` command:

```bash
arb-bot --help
```

Example commands:

- `arb-bot run` – start the arbitrage loop
- `arb-bot fetch` – fetch markets from enabled exchanges
- `arb-bot match` – run the matching engine
- `arb-bot execute` – execute pending trades
- `arb-bot paper` – force paper trading mode

Optional global flags:

- `--role` / `-r` – select the bot role (`collector`, `matcher`, `executor`)
- `--trading-mode` / `-m` – choose `paper` or `live`

## Testing

Run the test suite with:

```bash
pytest
```

The included smoke tests validate that configuration loading and the CLI bootstrapping behave as expected.

## Project Structure

```
arb_bot/
  arbitrage/
  config/
  data/
  execution/
  exchanges/
  matching/
  monitoring/
  risk/
  cli.py
  __main__.py
```

Each package serves as a placeholder ready to be extended with production logic.

## License

This project scaffold does not currently specify a license. Add one before distributing or deploying the software.
