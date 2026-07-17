│  │   ├── logging_config.py
│   ├── market.py
│   ├── indicators.py
│   ├── strategy.py
│   ├── risk.py
│   ├── logger.py
│   └── config.py
│
├── logs/
│   ├── bot.log
│   └── trade_log.csv
│
├── cli.py
├── requirements.txt
├── README.md
├── .env.example
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd trading_bot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```text
API_KEY=YOUR_BINANCE_TESTNET_API_KEY
API_SECRET=YOUR_BINANCE_TESTNET_API_SECRET
```

---

## Run a Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

## Run a Limit Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 60000
```

---

## Assumptions

- Binance Futures Testnet account is used.
- Valid API credentials are stored in the `.env` file.
- Internet connection is required.
- Python 3.10 or above is recommended.

---

## Logging

The application creates the following log files:

- `logs/bot.log` – API requests, responses, and errors.
- `logs/trade_log.csv` – Executed trade details.

---

## Technologies Used

- Python 3
- python-binance
- pandas
- ta
- python-dotenv

---

## Author

Sai Raju