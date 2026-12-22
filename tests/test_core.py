import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src'))
from tzbridge.core import convert, overlap
r = convert("2026-07-01 09:00", "Europe/Berlin", ["America/New_York", "Asia/Kolkata"])
assert r["America/New_York"].startswith("2026-07-01 03:00") and r["Asia/Kolkata"].startswith("2026-07-01 12:30")
assert overlap("2026-07-01", ["Europe/London", "Europe/Berlin"]) == [f"{h:02d}:00 UTC" for h in range(8, 15)]
print("ok")
