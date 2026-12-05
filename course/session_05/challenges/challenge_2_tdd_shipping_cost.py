# Starter code – Challenge 2
import math
import pytest


def shipping_cost(weight_kg: float, country: str = "RO", express: bool = False) -> float:
    # 1. Validate the weight and normalise the country code
    # 2. Pick the base rate and the rate per additional kilogram
    # 3. Additional kilograms started: math.ceil(weight_kg - 2), if weight_kg > 2
    # 4. Apply express and round to 2 decimals
    pass

# Verification tests (uncomment them once you complete the code):
# # Verification tests – Challenge 2
# assert shipping_cost(1.5) == 15.0
# assert shipping_cost(2) == 15.0                       # the boundary value: exactly 2 kg
# assert shipping_cost(2.01) == 20.0                    # one additional kilogram started
# assert shipping_cost(4.5) == 30.0                     # 2.5 additional kg -> 3 kg started
# assert shipping_cost(3, "de") == 55.0
# assert shipping_cost(2, express=True) == pytest.approx(22.5)
# assert shipping_cost(5, " fr ", express=True) == pytest.approx(112.5)
# with pytest.raises(ValueError, match="positive"):
#     shipping_cost(0)
# with pytest.raises(ValueError, match="Country not deliverable: US"):
#     shipping_cost(1, "us")
# print("Challenge 2: all tests passed")   # → Challenge 2: all tests passed
