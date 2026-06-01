import time
import hmac
import hashlib
from urllib.parse import urlencode
import logging

try:
    import requests
except ImportError as exc:
    raise ImportError("Missing dependency requests. Install it with `pip install requests`.") from exc

logger = logging.getLogger("trading_bot")

class BinanceFuturesClient:
    def __init__(self, api_key, api_secret, base_url="https://testnet.binancefuture.com"):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

    def _generate_signature(self, query_string):
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def place_order(self, symbol, side, order_type, quantity, price=None):
        endpoint = "/fapi/v1/order"
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            "timestamp": int(time.time() * 1000)
        }
        
        if order_type.upper() == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC" # Good Till Cancelled is required for Limits

        # Generate Signature
        query_string = urlencode(params)
        signature = self._generate_signature(query_string)
        params["signature"] = signature

        url = f"{self.base_url}{endpoint}"
        logger.info(f"Sending POST request to {url} with params: {params}")

        try:
            response = self.session.post(url, params=params, timeout=10)
            return response.json(), response.status_code
        except requests.exceptions.RequestException as e:
            logger.error(f"Network error during API call: {e}")
            raise Exception("Network failure while reaching Binance API.")