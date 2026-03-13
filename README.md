# Trading Bot – Binance Futures Testnet

## 📌 Overview
This Python trading bot places **Market** and **Limit** orders on the **Binance Futures Testnet (USDT‑M)**.  
It validates inputs, logs all requests/responses, and provides a simple command‑line interface.

---

## ⚙️ Setup

### 1. Clone or Download
```bash
git clone https://github.com/yourusername/trading_bot.git
cd trading_botHere’s a complete README.md you can drop straight into your project folder:
# Trading Bot – Binance Futures Testnet

## 📌 Overview
This Python trading bot places **Market** and **Limit** orders on the **Binance Futures Testnet (USDT‑M)**.  
It validates inputs, logs all requests/responses, and provides a simple command‑line interface.

---

## ⚙️ Setup

### 1. Clone or Download
```bash
git clone https://github.com/yourusername/trading_bot.git
cd trading_bot


2. Install Dependencies
pip install -r requirements.txt


3. Binance Testnet Account
- Register at https://testnet.binancefuture.com
- Generate API Key and Secret
- Use these credentials when running the bot.

▶️ Usage
Run the CLI with required arguments:
Market Order
python cli.py place-order \
  --api-key YOUR_API_KEY \
  --api-secret YOUR_API_SECRET \
  --symbol BTCUSDT \
  --side BUY \
  --order-type MARKET \
  --quantity 0.01
python cli.py place-order \
  --api-key YOUR_API_KEY \
  --api-secret YOUR_API_SECRET \
  --symbol BTCUSDT \
  --side BUY \
  --order-type MARKET \
  --quantity 0.01


Limit Order
python cli.py place-order \
  --api-key YOUR_API_KEY \
  --api-secret YOUR_API_SECRET \
  --symbol BTCUSDT \
  --side SELL \
  --order-type LIMIT \
  --quantity 0.01 \
  --price 60000



📂 Project Structure
trading_bot/
  bot/
    client.py          # Binance client wrapper
    orders.py          # Order placement logic
    validators.py      # Input validation
    logging_config.py  # Logging setup
  cli.py               # CLI entry point
  requirements.txt     # Dependencies
  README.md            # Documentation



📝 Logs
- All API requests and responses are logged in trading_bot.log.
- Include at least one MARKET and one LIMIT order log in your submission



# Binance Futures Trading Bot

## Setup
- Install Python packages: `pip install requests`
- Run command:
  ```bash
  python cli.py --api-key YOUR_KEY --api-secret YOUR_SECRET --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.01
Features
- Market order placement
- Error handling
- Logging
Output Sample
Order placed successfully: {'orderId': ..., 'status': 'FILLED', ...}






