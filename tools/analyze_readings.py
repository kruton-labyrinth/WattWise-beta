"""Summarize a CSV of simulated WattWise room readings.

Expected columns: room, occupancy, ac_kw, lights_kw, computers_kw
Example: python analyze_readings.py ../data/sample_readings.csv
"""
import csv
import sys
from pathlib import Path


def as_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "occupied"}


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[1] / "data" / "sample_readings.csv"
    if not path.is_file():
        print(f"CSV file not found: {path}")
        return 1

    totals = {"ac_kw": 0.0, "lights_kw": 0.0, "computers_kw": 0.0}
    room_totals: dict[str, float] = {}
    avoidable_kw = 0.0
    rows = 0

    try:
        with path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            required = {"room", "occupancy", *totals.keys()}
            if not required.issubset(reader.fieldnames or []):
                raise ValueError(f"CSV must contain columns: {', '.join(sorted(required))}")
            for row in reader:
                room = row["room"].strip()
                usage = {key: float(row[key]) for key in totals}
                if any(value < 0 for value in usage.values()):
                    raise ValueError(f"Negative power reading found for {room}")
                power = sum(usage.values())
                rows += 1
                room_totals[room] = room_totals.get(room, 0.0) + power
                for key, value in usage.items():
                    totals[key] += value
                if not as_bool(row["occupancy"]):
                    avoidable_kw += power
    except (OSError, ValueError) as exc:
        print(f"Could not analyze readings: {exc}")
        return 1

    total_kw = sum(totals.values())
    print("WattWise - Simulated Building Energy Summary")
    print(f"Readings analyzed: {rows}")
    print(f"Total measured load: {total_kw:.2f} kW")
    print(f"  HVAC:      {totals['ac_kw']:.2f} kW")
    print(f"  Lighting:  {totals['lights_kw']:.2f} kW")
    print(f"  Computers: {totals['computers_kw']:.2f} kW")
    print(f"Potentially avoidable load in unoccupied rooms: {avoidable_kw:.2f} kW")
    if room_totals:
        room, power = max(room_totals.items(), key=lambda item: item[1])
        print(f"Highest-load room: {room} ({power:.2f} kW)")
    print("Note: These figures are based on simulated sample readings, not real meters.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
