import yfinance as yf

def fetch_data(symbols: str):
    data = yf.download(symbols)
    return data