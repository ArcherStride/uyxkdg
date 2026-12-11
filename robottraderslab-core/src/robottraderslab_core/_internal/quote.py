# free signals: https://194-242-56-10.sslip.io/m/gh
from dataclasses import dataclass


@dataclass(frozen=True, kw_only=True, slots=True)
class Quote:
    bid: float
    ask: float
    last: float | None
