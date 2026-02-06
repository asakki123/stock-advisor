import yfinance as yf
import pandas as pd
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Define Tickers
US_STOCKS = [
    "NVDA", "TSLA", "AAPL", "MSFT", "AMZN", "GOOGL", "META", "NFLX", "AMD", "INTC"
]

US_ETFS = [
    "SOXL", "SOXS", "TQQQ", "SQQQ", "QLD", "TSLL", "TSLQ", "NVDL", "NVDQ"
]

KR_STOCKS = [
    "005930.KS", # Samsung Electronics
    "000660.KS", # SK Hynix
    "373220.KS", # LG Energy Solution
    "207940.KS", # Samsung Biologics
    "005380.KS", # Hyundai Motor
    "000270.KS", # Kia
    "005490.KS", # POSCO Holdings
    "035420.KS", # NAVER
    "035720.KS", # Kakao
    "051910.KS", # LG Chem
]

# Combine for easier management if needed, but we keep separate lists for categorization.

def get_market_data(tickers: list[str], period="1d", interval="1m"):
    """
    Fetches market data for a list of tickers.
    Uses yfinance batch download for efficiency.
    """
    try:
        # Tickers string for yfinance
        tickers_str = " ".join(tickers)
        
        # Download data
        # auto_adjust=True handles splits/dividends better usually, but sticking to standard
        data = yf.download(tickers_str, period=period, interval=interval, group_by='ticker', progress=False)
        
        results = []
        
        for ticker in tickers:
            try:
                # Extract dataframe for specific ticker
                df = data[ticker]
                if df.empty:
                    continue
                
                # Get latest close and previous close (or open) to calculate change
                # For '1d', '1m', we look at the last two rows roughly or just current vs prev close
                # But '1d' history gives OHLC. 
                # Better approach for "Realtime" snapshot: Use Ticker.info or just last row of 1m data
                
                current_price = df['Close'].iloc[-1]
                
                # We need change from previous day close. 
                # interval='1d' might be better for 'change %', but '1m' is better for 'current price'.
                # Let's use '1d' for change calculation reference if needed, 
                # but 'yfinance' dataframes usually don't give 'prev_close' directly in a multi-index batch 1m download efficiently without fetching history.
                
                # Simplified approach for real-time rank:
                # Just get the latest price. 
                # For % Change, we should actually rely on `yf.Ticker(ticker).info` but that is slow for many stocks.
                # Batch download with `period="5d"` allows calculating simple change.
                
                # Let's try to get 'Open' of the day or 'Previous Close'.
                # If using 1m interval, getting the very first row of the day is tricky without timezones.
                
                # Alternative: Use "1d" data to get Change directly?
                # No, we want realtime.
                
                # Let's stick to: Download 5 days of 1d data to get prev close, 
                # and 1 day of 1m data to get current price? Too many requests.
                
                # Compromise: Use the last valid 'Close' as current price.
                # For Change, we calculate (Last - Open) or similar? 
                # Standard is (Last - Prev Close).
                
                # Let's just use yf.download(..., period="5d") and take the last two days close to calc change?
                # No, that's end-of-day data if we don't use '1m'.
                
                # Best approximation for "fast" batch:
                # just use the `yf.download` dataframe.
                # If we request period='5d', interval='1d', we get daily candles.
                # We can calculate % change from yesterday.
                # BUT this doesn't capture intra-day movement accurately if the '1d' candle is not updated in real-time (it usually is though).
                
                # Let's grab 1d data for quick Overview/Ranking.
                latest_close = float(df['Close'].iloc[-1])
                prev_close = float(df['Close'].iloc[-2]) if len(df) > 1 else latest_close
                if pd.isna(prev_close):
                     prev_close = latest_close # handling nan

                change_amount = latest_close - prev_close
                change_percent = (change_amount / prev_close) * 100
                
                # Perform AI Analysis
                from services.analyzer import analyze_stock
                analysis = analyze_stock(df)
                
                results.append({
                    "symbol": ticker,
                    "price": latest_close,
                    "change": change_amount,
                    "change_percent": change_percent,
                    "volume": int(df['Volume'].iloc[-1]),
                    "ai_score": analysis['score'],
                    "ai_verdict": analysis['verdict'],
                    "ai_reason": analysis['reason']
                })
                
            except Exception as e:
                logger.error(f"Error processing {ticker}: {e}")
                continue
                
        # Sort by change percent descending
        results.sort(key=lambda x: x['change_percent'], reverse=True)
        return results

    except Exception as e:
        logger.error(f"Failed to fetch market data: {e}")
        return []

def get_all_rankings():
    # We need enough history for Moving Averages (at least 60 days for 60MA)
    # Using 6mo to be safe.
    us_stocks = get_market_data(US_STOCKS, period="6mo", interval="1d")
    us_etfs = get_market_data(US_ETFS, period="6mo", interval="1d")
    kr_stocks = get_market_data(KR_STOCKS, period="6mo", interval="1d")
    
    return {
        "us_stocks": us_stocks,
        "us_etfs": us_etfs,
        "kr_stocks": kr_stocks
    }

if __name__ == "__main__":
    import json
    print(json.dumps(get_all_rankings(), indent=2))
