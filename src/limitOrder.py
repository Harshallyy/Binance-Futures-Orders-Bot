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
price = float(sys.argv[4])

if quantity <= 0 or price <= 0:
    print("Quantity and price must be greater than zero")
    logging.error("Invalid quantity or price")
    sys.exit(1)

print("Symbol:", symbol)
print("Side:", side)
print("Quantity:", quantity)
print("Price:", price)

try:
    logging.info(
        f"Limit order request | {symbol} | {side} | qty={quantity} | price={price}"
    )

    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=quantity,
        price=price,
        timeInForce="GTC"
    )

    print("Limit order placed")
    print(order)

    logging.info(f"Limit order success | orderId={order.get('orderId')}")

except Exception as e:
    print("Limit order failed:", e)
    logging.error(f"Limit order error | {e}")
