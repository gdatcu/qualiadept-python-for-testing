"""Session 1 – the examples from the Bonus Chapter."""

# -------------------- Example 1 --------------------
from decimal import Decimal
import math

index_float = 1000.0
index_exact = Decimal("1000")
for _ in range(10_000):
    change = 1.0001                                       # a small rise at every step
    index_float = math.floor(index_float * change * 1000) / 1000   # truncation to 3 decimals
    index_exact = index_exact * Decimal("1.0001")

print(round(index_float, 3), round(float(index_exact), 3))   # → 2709.573 2718.146

# -------------------- Example 2 --------------------
import unicodedata

text = "Notificare: Ștefan a trimis 👍🏽"
print(len(text))                         # → 30
print(text[:29])                         # → Notificare: Ștefan a trimis 👍
print(unicodedata.name(text[-1]))        # → EMOJI MODIFIER FITZPATRICK TYPE-4
