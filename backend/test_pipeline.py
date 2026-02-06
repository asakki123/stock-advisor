from services.market_data import get_all_rankings, get_market_data, US_STOCKS
from services.analyzer import analyze_stock
import yfinance as yf
import pandas as pd

def test_pipeline():
    print("Fetching full rankings (this may take a few seconds)...")
    rankings = get_all_rankings()
    
    print("\n--- US Stocks Top 3 ---")
    for stock in rankings['us_stocks'][:3]:
        print(f"{stock['symbol']}: {stock['price']} ({stock['change_percent']:.2f}%) | AI: {stock['ai_verdict']} ({stock['ai_score']}) - {stock['ai_reason']}")

    print("\n--- KR Stocks Top 3 ---")
    for stock in rankings['kr_stocks'][:3]:
        print(f"{stock['symbol']}: {stock['price']} ({stock['change_percent']:.2f}%) | AI: {stock['ai_verdict']} ({stock['ai_score']}) - {stock['ai_reason']}")
        
    print("\nTest Complete.")

if __name__ == "__main__":
    test_pipeline()
