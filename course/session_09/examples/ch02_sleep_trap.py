"""Session 9 – the offline examples from Chapter 2 (run and verified). Run with: python examples/ch02_sleep_trap.py"""

# -------------------- Example 1 --------------------
import random

rng = random.Random(2026)                                   # fixed seed: reproducible results
load_times = [rng.uniform(0.3, 1.6) for _ in range(1000)]   # 1000 runs, loading between 0.3 and 1.6 s


def with_sleep(seconds):
    failures = sum(1 for t in load_times if t > seconds)
    return failures, seconds * len(load_times)


def with_polling(poll=0.25):
    total = 0.0
    for t in load_times:
        waited = 0.0
        while waited < t:          # we check every 0.25 s until the element appears
            waited += poll
        total += waited
    return 0, total


for label, (fail, total) in [("sleep(1)", with_sleep(1)), ("sleep(2)", with_sleep(2)),
                             ("polling 0.25 s", with_polling())]:
    print(f"{label:<15} failures: {fail:>3} / 1000   total waiting time: {total / 60:5.1f} min")
# → sleep(1)        failures: 457 / 1000   total waiting time:  16.7 min
# → sleep(2)        failures:   0 / 1000   total waiting time:  33.3 min
# → polling 0.25 s  failures:   0 / 1000   total waiting time:  17.9 min

# -------------------- Example 2 --------------------
tests, sleeps_per_test, seconds = 300, 4, 2
per_run = tests * sleeps_per_test * seconds
runs_per_day = 6                     # on every important push + the nightly run
print(f"Per run: {per_run / 60:.0f} min of sleep; per day: {per_run * runs_per_day / 3600:.0f} h; "
      f"per year (250 working days): {per_run * runs_per_day * 250 / 3600:.0f} h")
# → Per run: 40 min of sleep; per day: 4 h; per year (250 working days): 1000 h
