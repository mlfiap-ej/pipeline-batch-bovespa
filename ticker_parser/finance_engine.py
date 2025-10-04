import yfinance as yf
from pandas.core.interchange.dataframe_protocol import DataFrame


def fetch_data(symbols: str) -> DataFrame:
    data: DataFrame = yf.download(symbols, period="1mo", interval="1d")
    return data