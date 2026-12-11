# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class SimulatedMarket:
    """A simulated exchange paired with the account that trades against it."""

    simulator: Any
    account: Any
