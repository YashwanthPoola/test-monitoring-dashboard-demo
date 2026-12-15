"""Generated demo data for the Test Monitoring Dashboard.

No real units, no serial numbers, no company data. Units are identified
only by model, station, and status.
"""
import random
from datetime import datetime, timedelta

MODELS = ["AI Server Rack", "GPU Server Rack"]
STATIONS = ["FAT", "PRETEST", "BURN-IN"]
SYMPTOMS = [
    "GPU link training failure",
    "NVLink port down",
    "Firmware version mismatch",
    "Network connectivity loss",
    "Power rail out of range",
    "Thermal threshold exceeded",
    "Memory training error",
    "Management controller unreachable",
]


def generate_units(seed=42, count=36):
    rng = random.Random(seed)
    now = datetime.now()
    units = []
    for i in range(count):
        status = rng.choices(
            ["RUNNING", "FAILED", "PASSED", "HUNG", "ALERT"],
            weights=[55, 25, 10, 6, 4],
        )[0]
        started = now - timedelta(minutes=rng.randint(5, 600))
        units.append(
            {
                "id": f"demo-{i + 1}",
                "model": rng.choice(MODELS),
                "station": rng.choice(STATIONS),
                "status": status,
                "symptom": rng.choice(SYMPTOMS) if status in ("FAILED", "ALERT", "HUNG") else None,
                "location": f"Row {rng.choice('ABCD')} · Rack {rng.randint(1, 12)}",
                "started_at": started.isoformat(timespec="minutes"),
                "updated_at": (started + timedelta(minutes=rng.randint(1, 90))).isoformat(timespec="minutes"),
            }
        )
    return units


def generate_passed_history(seed=7):
    rng = random.Random(seed)
    today = datetime.now().date()
    monday = today - timedelta(days=today.weekday())
    history = []
    for day_offset in range((today - monday).days + 1):
        day = monday + timedelta(days=day_offset)
        for _ in range(rng.randint(4, 14)):
            history.append(
                {
                    "model": rng.choice(MODELS),
                    "station": "FAT",
                    "status": "PASSED",
                    "passed_at": f"{day.isoformat()}T{rng.randint(6, 22):02d}:{rng.randint(0, 59):02d}",
                }
            )
    return history
