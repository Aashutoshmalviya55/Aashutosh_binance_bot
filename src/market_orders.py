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

#Connect to Binance Testnet
client = Client(API_KEY, API_SECRET, testnet=True)
print("Connected to Binance Futures Testnet")


# Function to check inputs
def check_inputs(symbol, side, qty):
    if side.upper() != "BUY" and side.upper() != "SELL":
        return False, "Side must be BUY or SELL"

    if not isinstance(qty, (int, float)) or qty <= 0:
        return False, "Quantity must be a positive number"

    if len(symbol) < 6:
        return False, "Symbol looks invalid (example: BTCUSDT)"

    return True, ""

def market_order(symbol, side, qty):
    valid, msg = check_inputs(symbol, side, qty)

    if not valid:
        print(f"Validation Error: {msg}")
        logging.error(f"Validation Error: {msg}")
        return

    order = client.futures_create_order(
        symbol=symbol.upper(),
        side=side.upper(),
        type="MARKET",
        quantity=qty,
    )

    print(f"{side.upper()} {qty} {symbol.upper()} (Market Order)")
    logging.info(f"Market Order Success: {order}")


#CLI Loop
print("\n : Binance Futures Testnet Trading Bot")
print("Type: BUY <symbol> <qty> | SELL <symbol> <qty> | EXIT\n")

while True:
    cmd = input("Place Order: ").strip()

    if cmd.upper() == "EXIT":
        break

    parts = cmd.split()

    if len(parts) != 3:
        print(" Use format: BUY/SELL SYMBOL QTY")
        continue

    side, symbol, qty_str = parts

    # check if qty is number
    if qty_str.replace(".", "", 1).isdigit():
        qty = float(qty_str)
        market_order(symbol, side, qty)
    else:
        print("Quantity must be a number")



