import xml.etree.ElementTree as ET
from pathlib import Path


BASE_DIR = Path("data/traffic")


SCENARIOS = {
    "Baseline": "mixed_tripinfo.xml",
    "Road Closure": "best_closure_tripinfo.xml",
    "Increased Demand": "high_demand_tripinfo.xml",
    "Signal Timing": "signal_timing_tripinfo.xml",
    "Traffic Composition": "composition_tripinfo.xml",
}


def read_tripinfo(filename):
    filepath = BASE_DIR / filename

    if not filepath.exists():
        print(f"ERROR: File not found: {filepath}")
        return None

    root = ET.parse(filepath).getroot()
    trips = root.findall("tripinfo")

    if not trips:
        print(f"ERROR: No tripinfo records found in {filepath}")
        return None

    durations = [float(t.get("duration", 0)) for t in trips]
    waiting = [float(t.get("waitingTime", 0)) for t in trips]
    time_loss = [float(t.get("timeLoss", 0)) for t in trips]
    route_length = [float(t.get("routeLength", 0)) for t in trips]

    return {
        "completed_trips": len(trips),
        "avg_travel_time": sum(durations) / len(durations),
        "avg_waiting_time": sum(waiting) / len(waiting),
        "avg_time_loss": sum(time_loss) / len(time_loss),
        "avg_route_length": sum(route_length) / len(route_length),
    }


def percentage_change(value, baseline):
    if baseline == 0:
        return 0

    return ((value - baseline) / baseline) * 100


results = {}

print("=" * 75)
print("ROAD NETWORK MODELING - SCENARIO ANALYSIS")
print("=" * 75)

for scenario, filename in SCENARIOS.items():
    data = read_tripinfo(filename)

    if data is not None:
        results[scenario] = data

        print(f"\n{scenario}")
        print("-" * 40)
        print(f"Completed trips       : {data['completed_trips']}")
        print(f"Average travel time   : {data['avg_travel_time']:.2f} s")
        print(f"Average waiting time   : {data['avg_waiting_time']:.2f} s")
        print(f"Average time loss      : {data['avg_time_loss']:.2f} s")
        print(f"Average route length   : {data['avg_route_length']:.2f} m")


# Compare against baseline
if "Baseline" in results:

    baseline = results["Baseline"]

    print("\n")
    print("=" * 75)
    print("CHANGE FROM BASELINE")
    print("=" * 75)

    for scenario, data in results.items():

        if scenario == "Baseline":
            continue

        print(f"\n{scenario}")
        print("-" * 40)

        travel_change = percentage_change(
            data["avg_travel_time"],
            baseline["avg_travel_time"]
        )

        waiting_change = percentage_change(
            data["avg_waiting_time"],
            baseline["avg_waiting_time"]
        )

        loss_change = percentage_change(
            data["avg_time_loss"],
            baseline["avg_time_loss"]
        )

        route_change = percentage_change(
            data["avg_route_length"],
            baseline["avg_route_length"]
        )

        print(f"Travel time change    : {travel_change:+.2f}%")
        print(f"Waiting time change   : {waiting_change:+.2f}%")
        print(f"Time loss change      : {loss_change:+.2f}%")
        print(f"Route length change   : {route_change:+.2f}%")

print("\n")
print("=" * 75)
print("ANALYSIS COMPLETE")
print("=" * 75)