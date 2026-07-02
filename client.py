import logging
import os

logging.basicConfig(
    filename='trading_bot.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class BinanceClient:
    def __init__(self, api_key=None, api_secret=None, testnet=True):
        self.testnet = testnet
        if api_key and api_secret:
            try:
                from binance.client import Client
                self.client = Client(api_key, api_secret, testnet=testnet)
                if testnet:
                    self.client.API_URL = 'https://testnet.binancefuture.com'
                logging.info("Connected to Binance Testnet")
            except ImportError:
                print("python-binance not installed. Running in mock mode.")
                self.client = None
        else:
            self.client = None
            logging.info("Running in MOCK MODE - No real API calls")

    def place_order(self, symbol, side, order_type, quantity, price=None):
        if not self.client:
            # Mock response
            mock_order = {
                "orderId": 123456789,
                "symbol": symbol,
                "status": "FILLED" if order_type == "MARKET" else "NEW",
                "side": side,
                "type": order_type,
                "origQty": str(quantity),
                "price": str(price) if price else "MARKET",
                "avgPrice": str(price) if price else "65000.0"
            }
            logging.info(f"MOCK ORDER PLACED: {side} {quantity} {symbol}")
            return mock_order

        # Real order (if API keys provided)
        try:
            from binance.client import Client
            if order_type == "MARKET":
                order = self.client.futures_create_order(
                    symbol=symbol, side=side, type="MARKET", quantity=quantity)
            else:
                order = self.client.futures_create_order(
                    symbol=symbol, side=side, type="LIMIT", 
                    timeInForce="GTC", quantity=quantity, price=price)
            logging.info(f"REAL ORDER PLACED: {order}")
            return order
        except Exception as e:
            logging.error(f"Order failed: {e}")
            raise