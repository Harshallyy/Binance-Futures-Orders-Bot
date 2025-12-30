from binance.client import Client
from dotenv import load_dotenv
import os
import sys
import logging

load_dotenv()

logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

api_key = os.getenv("BINANCE_API_KEY")
api_secret = os.getenv("BINANCE_API_SECRET")

client = Client(api_key, api_secret, testnet=True)

symbol = sys.argv[1]
side = sys.argv[2].upper()
quantity = float(sys.argv[3])

if quantity <= 0:
    print("Quantity must be greater than zero")
    logging.error("Invalid quantity")
    sys.exit(1)

print("Symbol:", symbol)
print("Side:", side)
print("Quantity:", quantity)

try:
    logging.info(f"Market order request | {symbol} | {side} | {quantity}")

    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity
    )

    print("Market order placed")
    print(order)

    logging.info(f"Market order success | orderId={order.get('orderId')}")

except Exception as e:
    print("Market order failed:", e)
    logging.error(f"Market order error | {e}")
