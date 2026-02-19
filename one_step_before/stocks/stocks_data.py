import pandas as pd
from typing import Optional
from one_step_before.config.data_settings import (
    DataSettings,
    YFinanceSettings,
    DataSources,
)
import yfinance as yf
from pathlib import Path


class StocksData:
    def __init__(self, stock_symbol: Optional[str] = None):
        self._config(stock_symbol)

    def _config(self, stock_symbol: str | None):
        try:
            self.data_settings = DataSettings()
            self._ensure_dir(self.data_settings.bronze_path)
            self._ensure_dir(self.data_settings.silver_path)
            self._ensure_dir(self.data_settings.gold_path)
            if self.data_settings.source == DataSources.YFINANCE:
                self._yfinance_config(stock_symbol)
            elif self.data_settings.source == DataSources.MASSIVE:
                pass
            self.file_name = f"{self.yfinance_settings.ticker}_{self.yfinance_settings.interval.value}.csv"
        except Exception as e:
            print(f"Error loading configuration: {e}")
            raise

    def _yfinance_config(self, stock_symbol: str | None):
        if stock_symbol is not None:
            self.yfinance_settings = YFinanceSettings(ticker=stock_symbol)
        else:
            self.yfinance_settings = YFinanceSettings()

    def _ensure_dir(self, path: str):
        path = Path(path)
        path.mkdir(parents=True, exist_ok=True)

    def _bronze_data(self) -> pd.DataFrame:
        if self.data_settings.source == DataSources.YFINANCE:
            return self._yfinance_data()
        elif self.data_settings.source == DataSources.MASSIVE:
            pass

    def _yfinance_data(self) -> pd.DataFrame:
        ticker = self.yfinance_settings.ticker
        interval = self.yfinance_settings.interval.value
        self.file_path = f"{self.data_settings.bronze_path}/{self.file_name}"
        if self._file_exists(self.file_path):
            data = self._read_data(self.file_path)
            last_date = data.index[-1]
            new_data = yf.Ticker(ticker).history(interval=interval, start=last_date)
            if not new_data.empty:
                new_data.index = new_data.index.tz_localize(None)
                data = pd.concat([data, new_data])
                data = data[~data.index.duplicated(keep="last")]
            return data
        else:
            ticker = yf.Ticker(ticker)
            data = ticker.history(interval=interval, period="max")
            data.index = data.index.tz_localize(None)
            return data

    def _file_exists(self, path: str) -> bool:
        return Path(path).exists()

    def _silver_data(self, bronze_data: pd.DataFrame) -> pd.DataFrame:
        pass

    def _gold_data(self, silver_data: pd.DataFrame) -> pd.DataFrame:
        pass

    def _write_data(self, data: pd.DataFrame, path: str):
        data.to_csv(path, index=True)

    def _read_data(self, path: str) -> pd.DataFrame:
        return pd.read_csv(path, index_col=0, parse_dates=True)

    def etl(self):
        bronze_data = self._bronze_data()
        self._write_data(
            bronze_data, f"{self.data_settings.bronze_path}/{self.file_name}"
        )
