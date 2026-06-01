from bot.client import BinanceFuturesClient
from bot.validators import validate_inputs
import logging
import json

logger = logging.getLogger("trading_bot")

def execute_order(api_key, api_secret, symbol, side, order_type, quantity, price=None):
    try:
        # 1. Validate inputs locally to save API calls
        validate_inputs(symbol, side, order_type, quantity, price)

        # 2. Initialize Client
        client = BinanceFuturesClient(api_key, api_secret)

        # 3. Print Output Summary
        print("\n--- Order Request Summary ---")
        print(f"Symbol:   {symbol.upper()}")
        print(f"Side:     {side.upper()}")
        print(f"Type:     {order_type.upper()}")
        print(f"Quantity: {quantity}")
        if order_type.upper() == "LIMIT":
            print(f"Price:    {price}")
        print("-----------------------------\n")

        # 4. Execute Order
        response, status_code = client.place_order(symbol, side, order_type, quantity, price)

        # 5. Handle Response
        if status_code == 200:
            print("✅ SUCCESS: Order placed successfully!")
            print(f"Order ID:     {response.get('orderId')}")
            print(f"Status:       {response.get('status')}")
            print(f"Executed Qty: {response.get('executedQty')}")
            print(f"Avg Price:    {response.get('avgPrice', 'N/A')}\n")
            logger.info(f"Order Success: {json.dumps(response)}")
        else:
            print("❌ FAILURE: Failed to place order.")
            print(f"Error Message: {response.get('msg')}")
            print(f"Error Code:    {response.get('code')}\n")
            logger.error(f"API Error ({status_code}): {json.dumps(response)}")

    except ValueError as e:
        print(f"⚠️ VALIDATION ERROR: {e}\n")
        logger.error(f"Validation Error: {e}")
    except Exception as e:
        print(f"🚨 SYSTEM ERROR: An unexpected error occurred. Check trading_bot.log.\n")
        logger.exception(f"Unexpected Error: {e}")