import math
import pytest


RATES = {"RO": (15.0, 5.0), "DE": (45.0, 10.0), "FR": (45.0, 10.0),
         "IT": (45.0, 10.0), "HU": (45.0, 10.0), "BG": (45.0, 10.0)}


def shipping_cost(weight_kg: float, country: str = "RO", express: bool = False) -> float:
    if weight_kg <= 0:
        raise ValueError("Weight must be positive")
    code = country.strip().upper()
    if code not in RATES:
        raise ValueError(f"Country not deliverable: {code}")
    base, per_kg = RATES[code]
    extra_kg = math.ceil(weight_kg - 2) if weight_kg > 2 else 0
    cost = base + extra_kg * per_kg
    if express:
        cost *= 1.5
    return round(cost, 2)


# Verification tests – Challenge 2
assert shipping_cost(1.5) == 15.0
assert shipping_cost(2) == 15.0                       # the boundary value: exactly 2 kg
assert shipping_cost(2.01) == 20.0                    # one additional kilogram started
assert shipping_cost(4.5) == 30.0                     # 2.5 additional kg -> 3 kg started
assert shipping_cost(3, "de") == 55.0
assert shipping_cost(2, express=True) == pytest.approx(22.5)
assert shipping_cost(5, " fr ", express=True) == pytest.approx(112.5)
with pytest.raises(ValueError, match="positive"):
    shipping_cost(0)
with pytest.raises(ValueError, match="Country not deliverable: US"):
    shipping_cost(1, "us")
print("Challenge 2: all tests passed")   # → Challenge 2: all tests passed
