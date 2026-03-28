import logging
import random
import time

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Request: {symbol} {side} {order_type} {quantity} {price}")

        # Simulate delay (like real API)
        time.sleep(2)

        order = {
            "orderId": random.randint(100000, 999999),
            "status": "FILLED",
            "executedQty": quantity,
            "avgPrice": price if price else "market_price"
        }

        logging.info(f"Response: {order}")

        return order

    except Exception as e:
        logging.error(f"Error: {str(e)}")
        raise e