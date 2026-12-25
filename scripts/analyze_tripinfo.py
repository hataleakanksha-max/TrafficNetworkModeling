import xml.etree.ElementTree as ET
import statistics

FILE = "data/traffic/test_tripinfo.xml"

print("Loading TripInfo results...")

tree = ET.parse(FILE)
root = tree.getroot()

trips = root.findall("tripinfo")

if not trips:
    raise RuntimeError("No completed trips found.")

durations = []
route_lengths = []
waiting_times = []
time_losses = []

for trip in trips:

    durations.append(float(trip.get("duration", 0)))
    route_lengths.append(float(trip.get("routeLength", 0)))
    waiting_times.append(float(trip.get("waitingTime", 0)))
    time_losses.append(float(trip.get("timeLoss", 0)))


# Calculate average speed for each trip:
# speed = distance / time
speeds = []

for distance, duration in zip(route_lengths, durations):

    if duration > 0:
        speed = distance / duration
        speeds.append(speed)


print()
print("========================================")
print("       SUMO SIMULATION RESULTS")
print("========================================")

print(f"Completed trips       : {len(trips)}")

print()
print("Average travel time   : "
      f"{statistics.mean(durations):.2f} seconds")

print("Average route length  : "
      f"{statistics.mean(route_lengths):.2f} meters")

print("Average speed         : "
      f"{statistics.mean(speeds):.2f} m/s")

print("Average speed         : "
      f"{statistics.mean(speeds) * 3.6:.2f} km/h")

print("Average waiting time  : "
      f"{statistics.mean(waiting_times):.2f} seconds")

print("Average time loss     : "
      f"{statistics.mean(time_losses):.2f} seconds")

print()
print("========================================")