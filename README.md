# Stock Data Fetcher

This script fetches stock price close data from Yahoo Finance for the past 5 years and exports it as CSV files.

## Tickers
- LULU (Lululemon)
- XLY (Consumer Discretionary Select Sector SPDR Fund)
- XRT (SPDR S&P Retail ETF)

## Setup

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the script:
```bash
python fetch_stock_data.py
```

The script will create three CSV files:
- `LULU_close_prices.csv`
- `XLY_close_prices.csv`
- `XRT_close_prices.csv`

Each CSV file contains the date and close price for the past 5 years.

