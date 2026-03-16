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

TICKER = "KRW-BTC"
K_VALUE = 0.5 

def send_telegram(message):
    if not TG_TOKEN or not TG_CHAT_ID: return
    url = f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage"
    try:
        requests.post(url, json={"chat_id": TG_CHAT_ID, "text": message})
    except: pass

def get_target_price(ticker, k):
    df = pyupbit.get_ohlcv(ticker, interval="day", count=2)
    if df is None or len(df) < 2: return None
    return df.iloc[1]['open'] + (df.iloc[0]['high'] - df.iloc[0]['low']) * k

def get_balance(currency):
    upbit = pyupbit.Upbit(ACCESS_KEY, SECRET_KEY)
    balances = upbit.get_balances()
    for b in balances:
        if b['currency'] == currency and b['balance'] is not None:
            return float(b['balance'])
    return 0

def run_agent():
    send_telegram(f"🤖 Pure Python Volatility Breakout Bot Started!\nTarget: {TICKER} (K={K_VALUE})")
    upbit = pyupbit.Upbit(ACCESS_KEY, SECRET_KEY)
    is_bought_today = False
    
    while True:
        try:
            now = datetime.now()
            
            # Sell condition: 08:59 AM
            if now.hour == 8 and now.minute == 59:
                btc_balance = get_balance("BTC")
                if btc_balance > 0.00005: 
                    upbit.sell_market_order(TICKER, btc_balance)
                    time.sleep(2)
                    krw_balance = get_balance("KRW")
                    send_telegram(f"🌅 [Daily Liquidation]\nSold all {TICKER}!\nCurrent KRW Balance: {krw_balance:,.0f}")
                is_bought_today = False
                time.sleep(60) 
            
            # Buy condition: After 09:00 AM
            else:
                target_price = get_target_price(TICKER, K_VALUE)
                current_price = pyupbit.get_current_price(TICKER)
                
                if target_price and current_price:
                    if current_price >= target_price and not is_bought_today:
                        krw_balance = get_balance("KRW")
                        buy_amount = krw_balance * 0.999 # Account for fees
                        
                        if buy_amount > 5000:
                            upbit.buy_market_order(TICKER, buy_amount)
                            is_bought_today = True
                            send_telegram(f"🚀 [Breakout BUY]\nTarget Price ({target_price:,.0f}) broken!\nBought: {buy_amount:,.0f} KRW")

            time.sleep(1) 
            
        except Exception as e:
            send_telegram(f"❌ [Error] {e}")
            time.sleep(60)

if __name__ == "__main__":
    run_agent()