import xml.etree.ElementTree as ET
import statistics
from collections import defaultdict

FILE = "data/traffic/mixed_tripinfo.xml"

print("Loading baseline TripInfo...")

tree = ET.parse(FILE)
root = tree.getroot()

trips = root.findall("tripinfo")

if not trips:
    raise RuntimeError("No tripinfo records found.")

# --------------------------------------------------
# Store overall data
# --------------------------------------------------

durations = []
route_lengths = []
waiting_times = []
time_losses = []
speeds = []

# --------------------------------------------------
# Store data by vehicle type
# --------------------------------------------------

by_type = defaultdict(lambda: {
    "duration": [],
    "route_length": [],
    "waiting": [],
    "time_loss": [],
    "speed": []
})

# --------------------------------------------------
# Process every trip
# --------------------------------------------------

for trip in trips:

    vehicle_type = trip.get("vType")

    duration = float(trip.get("duration", 0))
    route_length = float(trip.get("routeLength", 0))
    waiting = float(trip.get("waitingTime", 0))
    time_loss = float(trip.get("timeLoss", 0))

    if duration > 0:
        speed = route_length / duration
    else:
        speed = 0

    # Overall
    durations.append(duration)
    route_lengths.append(route_length)
    waiting_times.append(waiting)
    time_losses.append(time_loss)
    speeds.append(speed)

    # Vehicle type
    by_type[vehicle_type]["duration"].append(duration)
    by_type[vehicle_type]["route_length"].append(route_length)
    by_type[vehicle_type]["waiting"].append(waiting)
    by_type[vehicle_type]["time_loss"].append(time_loss)
    by_type[vehicle_type]["speed"].append(speed)


# --------------------------------------------------
# Overall results
# --------------------------------------------------

print()
print("=" * 60)
print("              BASELINE SIMULATION RESULTS")
print("=" * 60)

print()
print("Total completed trips :", len(trips))

print()
print("OVERALL PERFORMANCE")
print("-" * 60)

print(
    f"Average travel time   : "
    f"{statistics.mean(durations):.2f} seconds"
)

print(
    f"Average route length  : "
    f"{statistics.mean(route_lengths):.2f} meters"
)

print(
    f"Average speed         : "
    f"{statistics.mean(speeds):.2f} m/s"
)

print(
    f"Average speed         : "
    f"{statistics.mean(speeds) * 3.6:.2f} km/h"
)

print(
    f"Average waiting time  : "
    f"{statistics.mean(waiting_times):.2f} seconds"
)

print(
    f"Average time loss     : "
    f"{statistics.mean(time_losses):.2f} seconds"
)


# --------------------------------------------------
# Vehicle-type results
# --------------------------------------------------

print()
print("=" * 60)
print("             VEHICLE TYPE PERFORMANCE")
print("=" * 60)

for vehicle_type in sorted(by_type):

    data = by_type[vehicle_type]

    print()
    print(f"Vehicle Type: {vehicle_type}")
    print("-" * 60)

    print(f"Trips                 : {len(data['duration'])}")

    print(
        f"Average travel time   : "
        f"{statistics.mean(data['duration']):.2f} s"
    )

    print(
        f"Average route length  : "
        f"{statistics.mean(data['route_length']):.2f} m"
    )

    print(
        f"Average speed         : "
        f"{statistics.mean(data['speed']) * 3.6:.2f} km/h"
    )

    print(
        f"Average waiting time  : "
        f"{statistics.mean(data['waiting']):.2f} s"
    )

    print(
        f"Average time loss     : "
        f"{statistics.mean(data['time_loss']):.2f} s"
    )


print()
print("=" * 60)
print("Baseline analysis completed successfully!")
print("=" * 60)