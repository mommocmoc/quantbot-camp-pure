import os
import time
import pyupbit
import requests
from datetime import datetime

# Environment variables
ACCESS_KEY = os.environ.get('UPBIT_ACCESS_KEY')
SECRET_KEY = os.environ.get('UPBIT_SECRET_KEY')
TG_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN')
TG_CHAT_ID = os.environ.get('TELEGRAM_CHAT_ID')

TICKERS = ["KRW-BTC", "KRW-ETH", "KRW-SOL", "KRW-XRP", "KRW-DOGE"]
TRADE_AMOUNT = 5000 
watch_status = {ticker: False for ticker in TICKERS}

def send_telegram(message):
    if not TG_TOKEN or not TG_CHAT_ID: return
    url = f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage"
    try:
        requests.post(url, json={"chat_id": TG_CHAT_ID, "text": message})
    except: pass

def execute_trade(ticker, side, amount_or_volume):
    upbit = pyupbit.Upbit(ACCESS_KEY, SECRET_KEY)
    if side == 'bid': return upbit.buy_market_order(ticker, amount_or_volume)
    else: return upbit.sell_market_order(ticker, amount_or_volume)

def check_and_trade(ticker):
    global watch_status
    try:
        df = pyupbit.get_ohlcv(ticker, interval="minute15", count=200)
        if df is None or df.empty: return
        
        delta = df['close'].diff(1)
        gains = delta.where(delta > 0, 0)
        losses = -delta.where(delta < 0, 0)
        rs = gains.ewm(com=13, adjust=False).mean() / losses.ewm(com=13, adjust=False).mean()
        rsi = 100 - (100 / (1 + rs))
        
        current_rsi = rsi.iloc[-1]
        current_price = df['close'].iloc[-1]
        
        if current_rsi <= 38 and not watch_status[ticker]:
            watch_status[ticker] = True
            send_telegram(f"👀 [Target Spotted: {ticker}] RSI: {current_rsi:.2f}")
        elif current_rsi > 42 and watch_status[ticker]:
            watch_status[ticker] = False
            
        if current_rsi < 33:
            execute_trade(ticker, "bid", TRADE_AMOUNT)
            send_telegram(f"🛒 [BUY: {ticker}] Price: {current_price:,.0f} | RSI: {current_rsi:.2f}")
            time.sleep(10)
            
        elif current_rsi > 67:
            balances = pyupbit.Upbit(ACCESS_KEY, SECRET_KEY).get_balances()
            currency = ticker.split('-')[1]
            coin_balance = avg_buy_price = 0
            for b in balances:
                if b['currency'] == currency: 
                    coin_balance = float(b['balance'])
                    avg_buy_price = float(b['avg_buy_price'])
            
            if coin_balance > 0 and current_price > avg_buy_price: 
                execute_trade(ticker, "ask", coin_balance)
                send_telegram(f"🚀 [SELL: {ticker}] Price: {current_price:,.0f} | RSI: {current_rsi:.2f}")

    except Exception as e:
        send_telegram(f"❌ [Error: {ticker}] {e}")

def run_agent():
    send_telegram(f"🤖 Pure Python RSI QuantBot Started!\nTargeting: {len(TICKERS)} coins")
    while True:
        for ticker in TICKERS:
            check_and_trade(ticker)
            time.sleep(0.5)
        time.sleep(60)

if __name__ == "__main__":
    run_agent()