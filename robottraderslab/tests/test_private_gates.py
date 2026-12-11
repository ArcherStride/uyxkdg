# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import pytest

from robottraderslab import _internal, bootstrap, live

GATES = [_internal, bootstrap, live]


@pytest.mark.parametrize("gate", GATES, ids=lambda gate: gate.__name__)
def test_every_listed_name_resolves(gate):
    missing = [name for name in gate.__all__ if not hasattr(gate, name)]

    assert not missing
