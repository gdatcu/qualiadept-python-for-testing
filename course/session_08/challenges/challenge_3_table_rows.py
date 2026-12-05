# Starter code – Challenge 3
def rows_to_dicts(headers, rows):
    """A list of rows (lists of texts) -> a list of dictionaries."""
    pass


def find_row(records, criteria):
    """The first row that matches all the criteria, otherwise None."""
    pass

# Verification tests:
# # Verification tests – Challenge 3
# headers = ["Id", "First (& Middle) Name", "Last Name"]
# rows = [["0420", "Lucas", "Andrade"], ["0421", " John ", "Tester2806"], ["0422", "John", ""]]
# records = rows_to_dicts(headers, rows)
# assert records[0] == {"Id": "0420", "First (& Middle) Name": "Lucas", "Last Name": "Andrade"}
# assert records[1]["First (& Middle) Name"] == "John"
# assert records[2]["Last Name"] is None
# assert find_row(records, {"Id": "0421"})["Last Name"] == "Tester2806"
# assert find_row(records, {"First (& Middle) Name": "John", "Last Name": None})["Id"] == "0422"
# assert find_row(records, {"Id": "9999"}) is None
# try:
#     rows_to_dicts(headers, [["0423", "Ana"]])
#     raise AssertionError("ValueError was expected")
# except ValueError:
#     pass
# print("Challenge 3: all tests passed")   # → Challenge 3: all tests passed
