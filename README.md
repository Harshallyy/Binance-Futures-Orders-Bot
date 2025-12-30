# Binance Futures Order Bot (Testnet)

This project is a command-line based trading bot built for Binance USDT-M Futures.
The main goal of this assignment was to understand backend API integration,
order execution flow, and proper logging.

The bot works on Binance Futures Testnet, so no real funds are used.

## Features
- Place Market Orders using CLI
- Place Limit Orders using CLI
- Basic input validation
- Logs all actions and errors in a log file

## Tech Stack
- Python
- Binance Futures API (Testnet)
- python-binance
- python-dotenv

## Setup
1. Create a virtual environment
2. Install dependencies:
   pip install python-binance python-dotenv

3. Create a `.env` file in the root folder:
   BINANCE_API_KEY=your_testnet_key
   BINANCE_API_SECRET=your_testnet_secret

## Usage

Market Order:
python src/market_order.py BTCUSDT BUY 0.01

Limit Order:
python src/limit_order.py BTCUSDT BUY 0.01 60000

## Notes
- This project uses Binance Futures Testnet
- No real money or withdrawals are involved
