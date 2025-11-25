#!/usr/bin/env python3
"""
Script to fetch stock price close data from Yahoo Finance for the past 5 years
and export it as CSV files.
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import os

def fetch_and_export_stock_data(ticker, years=5):
    """
    Fetch stock price close data for the specified ticker and export to CSV.
    
    Args:
        ticker (str): Stock ticker symbol
        years (int): Number of years of historical data to fetch
    """
    print(f"Fetching data for {ticker}...")
    
    # Calculate start date (5 years ago)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=years * 365)
    
    try:
        # Fetch data from Yahoo Finance
        stock = yf.Ticker(ticker)
        data = stock.history(start=start_date, end=end_date)
        
        if data.empty:
            print(f"Warning: No data found for {ticker}")
            return
        
        # Extract close prices and format dates for Excel
        close_data = data[['Close']].copy()
        close_data.columns = ['Close']
        
        # Reset index to make Date a column and format it as YYYY-MM-DD for Excel
        close_data = close_data.reset_index()
        close_data['Date'] = close_data['Date'].dt.strftime('%Y-%m-%d')
        
        # Export to CSV
        filename = f"{ticker}_close_prices.csv"
        close_data.to_csv(filename, index=False)
        
        print(f"✓ Successfully exported {len(close_data)} days of data to {filename}")
        print(f"  Date range: {close_data['Date'].iloc[0]} to {close_data['Date'].iloc[-1]}")
        
    except Exception as e:
        print(f"Error fetching data for {ticker}: {str(e)}")

def main():
    """Main function to fetch data for all tickers."""
    tickers = ['LULU', 'XLY', 'XRT']
    
    print("=" * 60)
    print("Fetching Stock Price Data from Yahoo Finance")
    print("=" * 60)
    print()
    
    for ticker in tickers:
        fetch_and_export_stock_data(ticker, years=5)
        print()
    
    print("=" * 60)
    print("All data fetched and exported successfully!")
    print("=" * 60)

if __name__ == "__main__":
    main()

