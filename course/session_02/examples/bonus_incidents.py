"""Session 2 – the examples from the Bonus Chapter (run and verified)."""

# -------------------- Example 1 --------------------
# hash() of small integers is stable...
print(hash(42), hash(True))     # → 42 1

# ...but for strings it changes from one interpreter start to the next.
# Run the script twice and compare:
print(f"hash('admin') in this run: {hash('admin')}")

# The practical consequence: the order of elements in a set of strings can vary between runs
roles = {"admin", "editor", "viewer", "auditor"}
print(sorted(roles))             # → ['admin', 'auditor', 'editor', 'viewer']

# -------------------- Example 2 --------------------
def positions_read(buffer_length: int, step: int, stop) -> list:
    """Simulates a parser that moves forward by `step` characters on each iteration."""
    p, positions = 0, []
    for _ in range(12):                      # safety net: at most 12 steps
        positions.append(p)
        p += step
        if stop(p, buffer_length):
            break
    return positions

# The buffer has 5 characters (positions 0-4); the parser jumps 2 at a time
with_equal = positions_read(5, 2, lambda p, n: p == n)
with_greater = positions_read(5, 2, lambda p, n: p >= n)
print(with_greater)                              # → [0, 2, 4]
print([p for p in with_equal if p >= 5][:4])     # → [6, 8, 10, 12]
