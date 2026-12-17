import requests
import time

TWELVE_API_KEY = "5045359477524ae58359ebd1f5038786"
TELEGRAM_TOKEN = "9101120085:AAGC3FnapCVqtRqFtS4KYmPkWrQshtvyuCs"
TELEGRAM_CHAT_ID = "797332870"

PAIRS = [
    ("EURUSD", "EUR/USD"),
    ("AUDJPY", "AUD/JPY"),
    ("NZDCHF", "NZD/CHF"),
    ("NZDJPY", "NZD/JPY"),
    ("NZDUSD", "NZD/USD"),
    ("USDCAD", "USD/CAD"),
    ("GOLD", "XAU/USD"),
    ("SILVER", "XAG/USD"),
    ("AUDUSD", "AUD/USD"),
    ("GBPUSD", "GBP/USD"),
    ("USDCHF", "USD/CHF"),
    ("USDJPY", "USD/JPY"),
    ("EURCHF", "EUR/CHF"),
    ("EURGBP", "EUR/GBP"),
    ("EURJPY", "EUR/JPY"),
    ("EURNZD", "EUR/NZD"),
    ("GBPAUD", "GBP/AUD"),
    ("GBPCAD", "GBP/CAD"),
    ("GBPCHF", "GBP/CHF"),
    ("GBPJPY", "GBP/JPY"),
    ("GBPNZD", "GBP/NZD"),
    ("NZDCAD", "NZD/CAD"),
]

def calc_dema(closes, period=50):
    k = 2/(period+1)
    ema1 = []
    e = closes[0]
    for i, c in enumerate(closes):
        e = c if i==0 else c*k + e*(1-k)
        ema1.append(e)
    ema2 = []
    e = ema1[0]
    for i, v in enumerate(ema1):
        e = v if i==0 else v*k + e*(1-k)
        ema2.append(e)
    return 2*ema1[-1] - ema2[-1]

def send_telegram(msg):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": TELEGRAM_CHAT_ID, "text": msg})

def check_pair(name, symbol):
    try:
        url = f"https://api.twelvedata.com/time_series?symbol={symbol}&interval=1h&outputsize=60&apikey={TWELVE_API_KEY}"
        data = requests.get(url).json()
        if "values" not in data:
            return None
        vals = list(reversed(data["values"]))
        closes = [float(v["close"]) for v in vals]
        last = closes[-1]
        prev = closes[-2]
        dema = calc_dema(closes, 50)
        if last > dema and prev > dema:
            return f"🔔 DEMA\n{name} قلب اخضر ✅ شراء مؤكد\nالسعر: {last:.4f} | DEMA: {dema:.4f}"
        if last < dema and prev < dema:
            return f"🔔 DEMA\n{name} قلب احمر 🔴 بيع مؤكد\nالسعر: {last:.4f} | DEMA: {dema:.4f}"
        return None
    except:
        return None

last_state = {}
send_telegram("✅ البوت اشتغل! هبعتلك تنبيه لكل زوج من الـ 22 زوج اول ما يقلب ويتأكد!")

while True:
    for name, symbol in PAIRS:
        msg = check_pair(name, symbol)
        if msg and last_state.get(name) != msg:
            send_telegram(msg)
            last_state[name] = msg
    time.sleep(3600)
