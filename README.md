# Binance Futures Testnet Trading Bot

A simplified Python CLI application that places Market and Limit orders on the Binance Futures Testnet (USDT-M). Built with a clean architecture, separating API logic from CLI commands, and utilizing direct REST calls with HMAC SHA256 signing for optimal performance and transparency.

## 🛠 Setup Steps

1. **Clone the repository / Extract the zip** and navigate to the root directory.
2. **Create a virtual environment (Optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```
3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Create a `.env` file** with `BINANCE_API_KEY` and `BINANCE_API_SECRET` set.
5. **Run the CLI:**
   ```bash
   python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
   ```