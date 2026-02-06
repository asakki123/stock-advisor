import pandas as pd
import numpy as np

def calculate_rsi(prices, period=14):
    """Calculates RSI manually to avoid complex dependencies."""
    delta = prices.diff()
    gain = (delta.where(delta > 0, 0)).fillna(0)
    loss = (-delta.where(delta < 0, 0)).fillna(0)
    
    avg_gain = gain.rolling(window=period, min_periods=1).mean()
    avg_loss = loss.rolling(window=period, min_periods=1).mean()
    
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

def analyze_stock(history_df):
    """
    Analyzes a single stock's history dataframe to produce a score and reason.
    Expects 'Close' column.
    """
    if history_df.empty or len(history_df) < 20: # Need enough data
        return {"score": 50, "verdict": "Wait", "reason": "Not enough data for analysis."}
    
    # Calculate Indicators
    closes = history_df['Close']
    current_price = closes.iloc[-1]
    
    # RSI (14)
    rsi = calculate_rsi(closes).iloc[-1]
    
    # Moving Averages
    ma5 = closes.rolling(window=5).mean().iloc[-1]
    ma20 = closes.rolling(window=20).mean().iloc[-1]
    ma60 = closes.rolling(window=60).mean().iloc[-1]
    
    # Simple Scoring Logic (0-100)
    score = 50
    reasons = []
    
    # RSI Logic
    if rsi < 30:
        score += 20
        reasons.append(f"RSI가 매우 낮아({rsi:.1f}) 과매도 상태입니다. 반등 기회일 수 있습니다!")
    elif rsi > 70:
        score -= 20
        reasons.append(f"RSI가 높아({rsi:.1f}) 과매수 상태입니다. 조정이 올 수 있으니 주의하세요.")
    else:
        reasons.append(f"RSI는 중립적입니다({rsi:.1f}).")

    # Trend Logic (MA)
    if current_price > ma20:
        score += 10
        reasons.append("주가가 20일 이동평균선 위에 있어 단기 상승세입니다.")
    else:
        score -= 10
        reasons.append("주가가 20일 이동평균선 아래에 있어 단기 하락세입니다.")
        
    if ma5 > ma20:
        score += 10
        reasons.append("단기 골든크로스 발생! 상승 모멘텀이 강합니다.")
    
    # Volatility / Crash logic
    prev_close = closes.iloc[-2]
    day_change = (current_price - prev_close) / prev_close
    
    if day_change < -0.05:
        score += 15 
        if current_price > ma60:
            reasons.append("오늘 큰 폭으로 하락했지만, 장기 추세는 여전히 상승세입니다. 저가 매수 기회!")
        else:
            score -= 10 
            reasons.append("큰 폭의 하락과 함께 하락세가 지속되고 있습니다. 떨어지는 칼날을 잡지 마세요.")
            
    # Normalize Score
    score = max(0, min(100, score))
    
    # Verdict
    if score >= 80:
        verdict = "강력 매수"
    elif score >= 60:
        verdict = "매수"
    elif score <= 20:
        verdict = "강력 매도"
    elif score <= 40:
        verdict = "매도"
    else:
        verdict = "관망"
        
    return {
        "score": int(score),
        "verdict": verdict,
        "reason": " ".join(reasons)
    }

def batch_analyze(market_data_list):
    """
    Simulated batch analysis because we don't have full history for everyone in simple list.
    We need history to do real analysis. 
    Integration Note: market_data.py needs to pass history or analyzer needs to fetch it.
    
    For now, let's update `market_data.py` to return 1-month history or calculate there?
    Better: Analyzer acts on the DF returned by `yf.download`.
    """
    pass 
