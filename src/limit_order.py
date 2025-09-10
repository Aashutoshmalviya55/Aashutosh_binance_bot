
from binance.client import Client
import logging
import os
from dotenv import load_dotenv

#Setup Logging
logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

#Load API Keys
load_dotenv()
API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")        

if not API_KEY or not API_SECRET:
    print("Please add API_KEY and API_SECRET to .env file")
    exit()

# Connect to Binance Testnet
client = Client(API_KEY, API_SECRET, testnet=True)
print("Connected to Binance Futures Testnet")


#Function to check inputs
def check_inputs(symbol, side, qty, price):
    if side.upper() not in ["BUY", "SELL"]:
        return False, "Side must be BUY or SELL"

    if not isinstance(qty, (int, float)) or qty <= 0:
        return False, "Quantity must be positive"

    if not isinstance(price, (int, float)) or price <= 0:
        return False, "Price must be positive"

    if len(symbol) < 6:
        return False, "Symbol looks invalid (example: BTCUSDT)"

    return True, ""


# Function to place LIMIT order
def limit_order(symbol, side, qty, price):
    valid, msg = check_inputs(symbol, side, qty, price)

    if not valid:
        print(f"Validation Error: {msg}")
        logging.error(f"Validation Error: {msg}")
        return

    order = client.futures_create_order(
        symbol=symbol.upper(),
        side=side.upper(),
        type="LIMIT",
        timeInForce="GTC",
        quantity=qty,
        price=price,
    )

    print(f"{side.upper()} {qty} {symbol.upper()} at {price} (Limit Order)")
    logging.info(f"Limit Order Success: {order}")


# CLI Loop
print("\n=== Binance Futures Testnet Limit Order Bot ===")
print("Type: BUY <symbol> <qty> <price> | SELL <symbol> <qty> <price> | EXIT\n")

while True:
    cmd = input("place order : ").strip()

    if cmd.upper() == "EXIT":
        break

    parts = cmd.split()

    if len(parts) != 4:
        print("Use format: BUY/SELL SYMBOL QTY PRICE")
        continue

    side, symbol, qty_str, price_str = parts

    if not qty_str.replace(".", "", 1).isdigit() or not price_str.replace(".", "", 1).isdigit():
        print("Quantity and Price must be numbers")
        continue

    qty = float(qty_str)
    price = float(price_str)

    limit_order(symbol, side, qty, price)
