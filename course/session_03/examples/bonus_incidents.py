"""Session 3 – the examples from the Bonus Chapter (run and verified)."""

# -------------------- Example 1 --------------------
import tempfile
from pathlib import Path

def keep_latest_reports(folder: Path, keep: int = 3) -> list[str]:
    """Keeps only the newest `keep` reports (the names contain an ISO date) and deletes the others."""
    reports = sorted(folder.glob("report_*.html"))
    for old in reports[:-keep]:
        old.unlink()
    return [p.name for p in sorted(folder.glob("report_*.html"))]

with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    for day in range(1, 8):
        (folder / f"report_2026-03-0{day}.html").write_text("<html></html>", encoding="utf-8")
    print(keep_latest_reports(folder))
# → ['report_2026-03-05.html', 'report_2026-03-06.html', 'report_2026-03-07.html']

# -------------------- Example 2 --------------------
def alarm_status(last_heartbeat_s: float, now_s: float, max_silence_s: float = 30) -> str:
    """An alarm system that has not reported for too long is considered DOWN."""
    silence = now_s - last_heartbeat_s
    if silence > max_silence_s:
        return f"ALERT: the alarm processor has not reported for {silence:.0f} s"
    return "OK"

print(alarm_status(last_heartbeat_s=1000, now_s=1012))    # → OK
print(alarm_status(last_heartbeat_s=1000, now_s=4600))    # → ALERT: the alarm processor has not reported for 3600 s

# -------------------- Example 3 --------------------
from pathlib import Path

def cleanup_target_naive(root: str) -> str:
    return f"{root}/*"                       # what the delete command receives

print(cleanup_target_naive("/home/ana/.local/share/Steam"))   # → /home/ana/.local/share/Steam/*
print(cleanup_target_naive(""))                                # → /*

def cleanup_target_safe(root: str) -> Path:
    if not root or not root.strip():
        raise ValueError("Refusing to delete: the application folder variable is empty")
    path = Path(root)
    if path == Path(path.anchor):
        raise ValueError(f"Refusing to delete the root of the system: {path}")
    return path

for value in ["/home/ana/.local/share/Steam", "", "/"]:
    try:
        print("OK:", cleanup_target_safe(value).as_posix())
    except ValueError as e:
        print("ValueError:", e)
# → OK: /home/ana/.local/share/Steam
# → ValueError: Refusing to delete: the application folder variable is empty
# → ValueError: Refusing to delete the root of the system: /
