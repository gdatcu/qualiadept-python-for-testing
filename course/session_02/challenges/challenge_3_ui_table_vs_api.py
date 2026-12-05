# Starter code – Challenge 3
def compare_table_with_api(ui_rows: list, api_items: list) -> dict:
    # 1. Turn the UI rows into a dictionary id (int) -> {"client": ..., "status": ...}
    #    (strip the spaces with strip())
    # 2. Build the same kind of dictionary for the API
    # 3. Key differences = missing / extra rows
    # 4. For the common IDs, compare every field
    pass

# Verification tests (uncomment them after you write your solution):
# # Verification tests – Challenge 3
# ui = [
#     ("1001", "Ana Pop ", "PAID"),
#     ("1002", "Dan Ilie", "PENDING"),
#     ("1004", "Eva Rus", "PAID"),
# ]
# api = [
#     {"id": 1001, "client": "Ana Pop", "status": "PAID"},
#     {"id": 1002, "client": "Dan Ilie", "status": "PAID"},
#     {"id": 1003, "client": "Ion Matei", "status": "CANCELLED"},
# ]
# report = compare_table_with_api(ui, api)
# assert report["missing_in_ui"] == [1003]
# assert report["extra_in_ui"] == [1004]
# assert report["mismatched"] == [{"id": 1002, "field": "status", "ui": "PENDING", "api": "PAID"}]
# assert compare_table_with_api([], []) == {"missing_in_ui": [], "extra_in_ui": [], "mismatched": []}
# print("Challenge 3: all tests passed")   # → Challenge 3: all tests passed
