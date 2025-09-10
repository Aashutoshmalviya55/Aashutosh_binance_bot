# Binance Futures Trading Bot (Testnet)

This project contains simple Python scripts for placing different types of orders on the **Binance Futures Testnet**.  
The bot supports **Market Orders, Limit Orders, OCO Orders, and TWAP Orders**.

---

### Order Types

### 1. Market Order
- Fastest way to buy or sell.  
- You only need to provide:
  - `type` (BUY / SELL)
  - `symbol` (e.g., BTCUSDT)
  - `quantity`  
- The order is executed immediately at the current market price.

### Example Commands
Market Order:

BUY BTCUSDT 0.01

---

### 2. Limit Order
- Lets you place an order at your chosen price.  
- You need to provide:
  - `type` (BUY / SELL)
  - `symbol`
  - `quantity`
  - `price`  
- The order will only be filled if the market reaches your set price.

### Example Commands

Limit Order:

SELL BTCUSDT 0.01 27000

---

### 3. OCO Order (One Cancels the Other)
- Used for setting **Take Profit (TP)** and **Stop Loss (SL)** together.  
- You need to provide:
  - `type` (BUY / SELL)
  - `symbol`
  - `quantity`
  - `entry price`
  - `TP price`
  - `SL price`  
- Once the entry order is filled, the bot will automatically place TP and SL orders.  
- When one is hit, the other is canceled.

### Example Commands

OCO Order:

BUY BTCUSDT 0.01 27000 27500 26500

---

### 4. TWAP Order (Time-Weighted Average Price)
- Splits a big order into smaller parts to reduce price impact.  
- You need to provide:
  - `type` (BUY / SELL)
  - `symbol`
  - `total quantity`
  - `number of parts` (how many times the order should be placed)
  - `delay` (time in seconds between each order)  
- Example: `BUY BTCUSDT 0.06 6 10` → Places **6 buy orders of 0.01 BTC every 10 seconds**.


### Example Commands

TWAP Order:

BUY BTCUSDT 0.06 6 10

---

## ⚙️ API Setup Instructions

1. Go to: [Binance Futures Testnet](https://testnet.binancefuture.com/en/futures/BTCUSDT)
2. Create a testnet account.
3. Navigate to the **API Management** section.
4. Create an API key → Copy your **API Key** and **API Secret**.
5. Save them in a `.env` file like this:
   ```env
   API_KEY=your_api_key_here
   API_SECRET=your_api_secret_here

▶️ How to Run

1. Extract the zip file of the project.

2. Set the path where the files are extracted.

3. Create and activate a Python virtual environment:

### install dependencis 
   pip install -r requirements.txt


### Run any bot script in CLI, for example

python binance/src/market_order.py

