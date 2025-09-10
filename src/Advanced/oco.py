from binance.client import Client
import os
from dotenv import load_dotenv

# Load keys
load_dotenv()
API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

if not API_KEY or not API_SECRET:
    print("Please add API_KEY and API_SECRET in .env file")
    exit()

# Connect to Binance Futures Testnet
client = Client(API_KEY, API_SECRET, testnet=True)
print("Connected to Binance Futures Testnet (OCO)")


# Place only entry order
def place_entry(symbol, side, qty, entry_price, tp_price, sl_price):
    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        timeInForce="GTC",
        quantity=qty,
        price=entry_price
    )
    print(f"Entry order placed at {entry_price}, Order ID: {order['orderId']}")

    return {
        "order_id": order["orderId"],
        "symbol": symbol,
        "side": side,
        "qty": qty,
        "tp": tp_price,
        "sl": sl_price
    }


# Check entry, if filled then place TP and SL
def check_and_place_oco(entry):
    order = client.futures_get_order(symbol=entry["symbol"], orderId=entry["order_id"])

    if order["status"] == "FILLED":
        opposite_side = "SELL" if entry["side"] == "BUY" else "BUY"

        tp = client.futures_create_order(
            symbol=entry["symbol"],
            side=opposite_side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=entry["qty"],
            price=entry["tp"]
        )

        sl = client.futures_create_order(
            symbol=entry["symbol"],
            side=opposite_side,
            type="STOP_MARKET",
            stopPrice=entry["sl"],
            quantity=entry["qty"]
        )

        print(f"OCO orders placed → TP={entry['tp']}, SL={entry['sl']}")
        return True
    else:
        print(f"Entry not filled yet. Status: {order['status']}")
        return False


# CLI 
print("\n=== Simple OCO Bot ===")
print("Step 1 → Place Entry Order")
print("Format: BUY/SELL SYMBOL QTY ENTRY_PRICE TAKE_PROFIT STOP_LOSS")
print("Step 2 → Type CHECK to place TP/SL after entry is filled\n")

last_entry = None

while True:
    cmd = input("Command: ").strip()

    if cmd.upper() == "EXIT":
        break

    if cmd.upper() == "CHECK":
        if last_entry:
            check_and_place_oco(last_entry)
        else:
            print("No entry order placed yet.")
        continue

    parts = cmd.split()
    if len(parts) != 6:
        print("Format: BUY/SELL SYMBOL QTY ENTRY_PRICE TAKE_PROFIT STOP_LOSS")
        continue

    side, symbol, qty, entry, tp, sl = parts

    try:
        qty = float(qty)
        entry = float(entry)
        tp = float(tp)
        sl = float(sl)
    except:
        print("QTY, ENTRY, TP, SL must be numbers")
        continue

    last_entry = place_entry(symbol, side.upper(), qty, entry, tp, sl)
