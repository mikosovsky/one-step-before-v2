from pydantic_settings import BaseSettings, SettingsConfigDict
from enum import Enum


class DataSources(str, Enum):
    YFINANCE = "yfinance"
    MASSIVE = "massive"


class DataSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", env_prefix="DATA_", extra="ignore"
    )
    source: DataSources = DataSources.YFINANCE
    bronze_path: str = "data/bronze"
    silver_path: str = "data/silver"
    gold_path: str = "data/gold"


class YFinanceInterval(str, Enum):
    ONE_MINUTE = "1m"
    TWO_MINUTES = "2m"
    FIVE_MINUTES = "5m"
    FIFTEEN_MINUTES = "15m"
    THIRTY_MINUTES = "30m"
    ONE_HOUR = "1h"
    TWO_HOURS = "2h"
    FOUR_HOURS = "4h"
    ONE_DAY = "1d"
    FIVE_DAYS = "5d"
    ONE_WEEK = "1wk"
    ONE_MONTH = "1mo"


class YFinanceSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="YFINANCE_",
        extra="ignore",
    )
    ticker: str
    interval: YFinanceInterval = YFinanceInterval.ONE_HOUR
