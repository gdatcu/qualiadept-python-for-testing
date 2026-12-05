# Starter code – Challenge 2
def build_execution_metrics(*test_results: dict) -> dict:
    # 1. test_results is a tuple of dictionaries
    # 2. Count the statuses; validate that they are only "passed" / "failed"
    # 3. Compute the average duration (beware of dividing by zero!)
    pass

# Verification tests (uncomment them after you write your solution):
# # Verification tests – Challenge 2
# r1 = {"name": "test_login", "status": "passed", "duration_ms": 420}
# r2 = {"name": "test_checkout", "status": "failed", "duration_ms": 1830}
# r3 = {"name": "test_logout", "status": "passed", "duration_ms": 95}
# assert build_execution_metrics(r1, r2, r3) == {
#     "total_tests": 3, "passed_tests": 2, "failed_tests": 1, "average_duration_ms": 781.7}
# assert build_execution_metrics() == {
#     "total_tests": 0, "passed_tests": 0, "failed_tests": 0, "average_duration_ms": 0.0}
# results = [r1, r3]
# assert build_execution_metrics(*results)["passed_tests"] == 2
# try:
#     build_execution_metrics({"name": "test_x", "status": "PASS", "duration_ms": 1})
#     raise AssertionError("a ValueError was expected")
# except ValueError as e:
#     assert "test_x" in str(e)
# print("Challenge 2: all tests passed")   # → Challenge 2: all tests passed
