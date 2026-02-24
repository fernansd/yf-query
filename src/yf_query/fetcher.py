import yfinance as yf
from datetime import datetime
import pandas as pd
from .db import get_session, StockData
from .ui import print_info, print_error, print_success

def fetch_and_store(ticker: str, window: str, frequency: str):
    print_info(f"Fetching data for {ticker} (window: {window}, freq: {frequency})...")
    try:
        stock = yf.Ticker(ticker)
        # yfinance history uses 'period' for window and 'interval' for frequency
        df = stock.history(period=window, interval=frequency)
        
        if df.empty:
            print_error(f"No data returned for {ticker}.")
            return
            
        session = get_session()
        
        # Determine if we have a timezone-aware datetime index, convert to naive UTC for sqlite
        if isinstance(df.index, pd.DatetimeIndex):
            if df.index.tz is not None:
                df.index = df.index.tz_convert('UTC').tz_localize(None)
            
        added = 0
        updated = 0
        
        for timestamp, row in df.iterrows():
            record = session.query(StockData).filter_by(
                ticker=ticker, 
                timestamp=timestamp.to_pydatetime()
            ).first()
            
            if record:
                # Update
                record.open_price = row.get('Open')
                record.high_price = row.get('High')
                record.low_price = row.get('Low')
                record.close_price = row.get('Close')
                record.volume = row.get('Volume')
                updated += 1
            else:
                # Insert
                new_record = StockData(
                    ticker=ticker,
                    timestamp=timestamp.to_pydatetime(),
                    open_price=row.get('Open'),
                    high_price=row.get('High'),
                    low_price=row.get('Low'),
                    close_price=row.get('Close'),
                    volume=row.get('Volume')
                )
                session.add(new_record)
                added += 1
                
        session.commit()
        print_success(f"Data stored successfully. Added: {added}, Updated: {updated}")
        
    except Exception as e:
        print_error(f"Failed to fetch or store data: {e}")
