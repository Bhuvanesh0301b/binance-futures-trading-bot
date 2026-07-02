import argparse
from bot.client import BinanceClient
import logging

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="BUY or SELL")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--quantity", required=True, type=float, help="Quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT)")
    parser.add_argument("--mock", action="store_true", help="Run in mock mode")

    args = parser.parse_args()

    if args.type == "LIMIT" and not args.price:
        print("Error: Price is required for LIMIT orders.")
        return

    # Use mock mode if flag is set
    if args.mock:
        client = BinanceClient(testnet=True)
    else:
        client = BinanceClient(api_key="YOUR_TESTNET_API_KEY", api_secret="YOUR_TESTNET_API_SECRET")

    print(f"\nPlacing {args.type} {args.side} order for {args.quantity} {args.symbol}...")

    try:
        order = client.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
        print("✅ Order placed successfully!")
        print(order)
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()