import csv
import xml.etree.ElementTree as ET
from pathlib import Path


BASE_DIR = Path("data/traffic")
OUTPUT_FILE = BASE_DIR / "scenario_results.csv"


SCENARIOS = {
    "Baseline": "mixed_tripinfo.xml",
    "Road Closure": "best_closure_tripinfo.xml",
    "Increased Demand": "high_demand_tripinfo.xml",
    "Signal Timing": "signal_timing_tripinfo.xml",
    "Traffic Composition": "composition_tripinfo.xml",
}


def read_tripinfo(filename):
    filepath = BASE_DIR / filename

    root = ET.parse(filepath).getroot()
    trips = root.findall("tripinfo")

    durations = [float(t.get("duration", 0)) for t in trips]
    waiting = [float(t.get("waitingTime", 0)) for t in trips]
    time_loss = [float(t.get("timeLoss", 0)) for t in trips]
    route_length = [float(t.get("routeLength", 0)) for t in trips]

    return {
        "completed_trips": len(trips),
        "avg_travel_time_s": sum(durations) / len(trips),
        "avg_waiting_time_s": sum(waiting) / len(trips),
        "avg_time_loss_s": sum(time_loss) / len(trips),
        "avg_route_length_m": sum(route_length) / len(trips),
    }


def change(value, baseline):
    if baseline == 0:
        return 0

    return ((value - baseline) / baseline) * 100


results = {}

for scenario, filename in SCENARIOS.items():
    results[scenario] = read_tripinfo(filename)


baseline = results["Baseline"]

rows = []

for scenario, data in results.items():

    rows.append({
        "Scenario": scenario,
        "Completed Trips": data["completed_trips"],
        "Average Travel Time (s)": round(data["avg_travel_time_s"], 2),
        "Average Waiting Time (s)": round(data["avg_waiting_time_s"], 2),
        "Average Time Loss (s)": round(data["avg_time_loss_s"], 2),
        "Average Route Length (m)": round(data["avg_route_length_m"], 2),
        "Travel Time Change (%)": round(
            change(data["avg_travel_time_s"], baseline["avg_travel_time_s"]), 2
        ),
        "Waiting Time Change (%)": round(
            change(data["avg_waiting_time_s"], baseline["avg_waiting_time_s"]), 2
        ),
        "Time Loss Change (%)": round(
            change(data["avg_time_loss_s"], baseline["avg_time_loss_s"]), 2
        ),
        "Route Length Change (%)": round(
            change(data["avg_route_length_m"], baseline["avg_route_length_m"]), 2
        ),
    })


fieldnames = list(rows[0].keys())

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)


print("=" * 75)
print("SCENARIO RESULTS EXPORTED")
print("=" * 75)

print(f"\nFile created:")
print(OUTPUT_FILE)

print(f"\nRows exported: {len(rows)}")

print("\nScenarios:")
for row in rows:
    print(
        f"{row['Scenario']}: "
        f"{row['Completed Trips']} trips, "
        f"{row['Average Travel Time (s)']} s travel time"
    )

print("\nCSV export completed successfully.")