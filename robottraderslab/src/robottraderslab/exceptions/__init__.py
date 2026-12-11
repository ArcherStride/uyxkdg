# free signals: https://194-242-56-10.sslip.io/m/gh
from robottraderslab_core.exceptions import (
    BotCriticalError,
    DataError,
    DownloadError,
    ExchangeConnectionError,
    ExchangeCriticalError,
    ExchangeRecoverableError,
    ExchangeTransientError,
    InsufficientMarginError,
    InvalidTimeframeError,
    MissingOhlcvDataError,
    NoOpenPositionError,
    ProfileConfigError,
    ProfileError,
    RateLimitExceededError,
    SymbolNotListedError,
)

StrategyCriticalError = BotCriticalError

__all__ = [
    "BotCriticalError",
    "DataError",
    "DownloadError",
    "ExchangeConnectionError",
    "ExchangeCriticalError",
    "ExchangeRecoverableError",
    "ExchangeTransientError",
    "InsufficientMarginError",
    "InvalidTimeframeError",
    "MissingOhlcvDataError",
    "NoOpenPositionError",
    "ProfileConfigError",
    "ProfileError",
    "RateLimitExceededError",
    "SymbolNotListedError",
]
