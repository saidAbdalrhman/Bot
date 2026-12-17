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

def calc_dema(closes, period=50
