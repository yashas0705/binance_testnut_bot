import argparse
import os
from bot.logger import setup_logger
from bot.orders import execute_order

try:
    from dotenv import load_dotenv
except ImportError as exc:
    print("❌ ERROR: Missing dependency python-dotenv. Install it with `pip install python-dotenv`.")
    raise SystemExit(1) from exc


def main():
    # Load env variables safely
    load_dotenv()
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        print("❌ ERROR: API credentials not found. Please set BINANCE_API_KEY and BINANCE_API_SECRET in your .env file.")
        return

    # Setup Logging
    setup_logger()

    # Setup CLI Argument Parsing
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side: BUY or SELL")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Quantity to trade")
    parser.add_argument("--price", type=float, help="Price (Required for LIMIT orders)")

    args = parser.parse_args()

    execute_order(
        api_key=api_key,
        api_secret=api_secret,
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price
    )

if __name__ == "__main__":
    main()