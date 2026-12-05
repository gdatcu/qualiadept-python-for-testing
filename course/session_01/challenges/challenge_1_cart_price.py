# Starter code
import re

def parse_cart_price(raw_text: str) -> float:
    # 1. Replace non-breaking spaces and strip whitespace at the ends
    # 2. Find the amount in Romanian format (e.g. 2.450,50)
    # 3. Remove the dots (thousands separator), turn the comma into a dot
    # 4. Return a float; if no amount is found, raise ValueError
    pass

# Verification tests:
# # Verification tests – Challenge 1
# assert parse_cart_price(" Preț Total: 2.450,50 RON \n") == 2450.5
# assert parse_cart_price("Preț Total: 99,90 RON") == 99.9
# assert parse_cart_price("Preț Total:\u00a01.234.567,00\u00a0RON") == 1234567.0
# try:
#     parse_cart_price("Coșul este gol")
#     raise AssertionError("ValueError was expected")
# except ValueError:
#     pass
# print("Challenge 1: all tests passed")   # → Challenge 1: all tests passed
