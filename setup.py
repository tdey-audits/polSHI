"""Setup file for the arbitrage bot package."""

from setuptools import find_packages, setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="arb-bot",
    version="0.1.0",
    author="Arbitrage Bot Team",
    description="Production-ready arbitrage bot for Kalshi and Polymarket",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(exclude=["tests", "tests.*"]),
    python_requires=">=3.8",
    install_requires=[
        "pydantic>=2.0.0",
        "pydantic-settings>=2.0.0",
        "httpx>=0.24.0",
        "websockets>=11.0",
        "sqlalchemy>=2.0.0",
        "redis>=4.5.0",
        "web3>=6.0.0",
        "typer>=0.9.0",
        "python-dotenv>=1.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.3.0",
            "pytest-asyncio>=0.21.0",
            "pytest-cov>=4.1.0",
            "black>=23.3.0",
            "ruff>=0.0.270",
            "mypy>=1.3.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "arb-bot=arb_bot.cli:cli",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Financial and Insurance Industry",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
