"""Session 2 – the examples from Chapter 2 (run and verified)."""

# -------------------- Example 1 --------------------
import timeit

id_list = list(range(100_000))
id_set = set(id_list)
target = 99_999                      # worst case for the list: the last element

list_time = timeit.timeit(lambda: target in id_list, number=100)
set_time = timeit.timeit(lambda: target in id_set, number=100)
print(target in id_list, target in id_set)   # → True True
print(set_time < list_time)                  # → True

# -------------------- Example 2 --------------------
coverage = {}
coverage[("Chrome", "Windows")] = "PASS"          # tuple as a composite key: OK
coverage[("Firefox", "Linux")] = "FAIL"
print(coverage[("Chrome", "Windows")])            # → PASS

try:
    coverage[["Safari", "macOS"]] = "PASS"        # list as a key: not allowed
except TypeError as e:
    print("TypeError:", e)                        # → TypeError: unhashable type: 'list'

# frozenset: an immutable set, handy as a key for a combination of permissions
roles = {frozenset({"read", "write"}): "editor", frozenset({"read"}): "viewer"}
print(roles[frozenset({"write", "read"})])        # → editor
