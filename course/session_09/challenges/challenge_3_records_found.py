# Starter code – Challenge 3
def records_found(text):
    """'(12) Records Found' -> 12; 'No Records Found' -> 0."""
    pass

# Verification tests:
# # Verification tests – Challenge 3
# assert records_found("(12) Records Found") == 12
# assert records_found("(2) Records Found") == 2
# assert records_found("  (1) Record Found ") == 1
# assert records_found("No Records Found") == 0
# assert records_found("(0) records found") == 0
# for bad in ["12 Records Found", "(abc) Records Found", "Records Found", ""]:
#     try:
#         records_found(bad)
#         raise AssertionError(f"ValueError was expected for {bad!r}")
#     except ValueError:
#         pass
# print("Challenge 3: all tests passed")   # → Challenge 3: all tests passed
