from binance.client import Client
import os
import time
from dotenv import load_dotenv

# Load API keys
load_dotenv()
API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

if not API_KEY or not API_SECRET:
    print("Please add API_KEY and API_SECRET in .env file")
    exit()

# Connect to Binance Futures Testnet
client = Client(API_KEY, API_SECRET, testnet=True)
print("Connected to Binance Futures Testnet (TWAP)")


# Place TWAP orders
def twap_order(symbol, side, total_qty, parts, delay):
  
    qty_each = round(total_qty / parts, 3)
    print(f"Placing {parts} orders of {qty_each} {symbol} ({side})")

    for i in range(parts):
        order = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type="MARKET",
            quantity=qty_each
        )
        print(f"Order {i+1}/{parts} placed → {qty_each} {symbol}, ID: {order['orderId']}")
        time.sleep(delay)



#  CLI
print("\n=== Simple TWAP Bot ===")
print("Format: BUY/SELL SYMBOL TOTAL_QTY PARTS DELAY_SEC")
print("Example: BUY BTCUSDT 0.01 5 10   (means 0.002 BTC each, every 10 sec)\n")

while True:
    cmd = input("place order: ").strip()

    if cmd.upper() == "EXIT":
        break

    parts = cmd.split()
    if len(parts) != 5:
        print("Format: BUY/SELL SYMBOL TOTAL_QTY PARTS DELAY_SEC")
        continue

    side, symbol, qty_str, parts_str, delay_str = parts

    try:
        total_qty = float(qty_str)
        parts = int(parts_str)
        delay = int(delay_str)
    except:
        print("Quantity must be number, Parts and Delay must be integers")
        continue

    twap_order(symbol, side, total_qty, parts, delay)
