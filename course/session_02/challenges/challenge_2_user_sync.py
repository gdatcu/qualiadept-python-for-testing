# Starter code – Challenge 2
from collections import Counter

def find_user_discrepancies(primary_users: list, secondary_users: list) -> dict:
    # 1. Which primary users are missing from the secondary? (set difference)
    # 2. Which users appear more than once in the secondary? (Counter)
    # 3. Return both results as sorted lists
    pass

# Verification tests (uncomment them after you write your solution):
# # Verification tests – Challenge 2
# primary = ["ana", "dan", "eva", "ion", "mara"]
# secondary = ["dan", "eva", "dan", "ion", "zoe", "eva", "eva"]
# result = find_user_discrepancies(primary, secondary)
# assert result == {"missing_in_secondary": ["ana", "mara"], "duplicates_in_secondary": ["dan", "eva"]}
# assert find_user_discrepancies(["a", "b"], ["b", "a"]) == {"missing_in_secondary": [], "duplicates_in_secondary": []}
# assert find_user_discrepancies([], ["x", "x"]) == {"missing_in_secondary": [], "duplicates_in_secondary": ["x"]}
# print("Challenge 2: all tests passed")   # → Challenge 2: all tests passed
