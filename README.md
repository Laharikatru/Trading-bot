# Trading Bot - Binance Futures Testnet
Order execution is simulated due to API access restrictions on Binance testnet. Structure and logic remain identical to real implementation.
## Setup

1. Install dependencies:
pip install -r requirements.txt

2. Add API keys in .env file

3. Run examples:

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 30000

## Logs
Logs are saved in bot.log

## Assumptions
- Using Binance Futures Testnet
- Only MARKET and LIMIT orders implemented