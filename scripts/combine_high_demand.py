import xml.etree.ElementTree as ET


input_files = [
    "data/traffic/high_demand_motorcycle_trips.xml",
    "data/traffic/high_demand_auto_trips.xml",
    "data/traffic/high_demand_car_trips.xml",
    "data/traffic/high_demand_bus_trips.xml",
    "data/traffic/high_demand_truck_trips.xml",
]

output_file = "data/traffic/high_demand_trips.xml"


print("Combining high-demand traffic files...")

trips = []

for file in input_files:

    print("Reading:", file)

    tree = ET.parse(file)
    root = tree.getroot()

    file_trips = root.findall("trip")

    print("  Trips:", len(file_trips))

    trips.extend(file_trips)


print()
print("Trips before sorting:", len(trips))


# Sort vehicles by departure time
trips.sort(key=lambda trip: float(trip.get("depart")))


root = ET.Element("routes")

for trip in trips:
    root.append(trip)


tree = ET.ElementTree(root)

ET.indent(tree, space="    ")

tree.write(
    output_file,
    encoding="UTF-8",
    xml_declaration=True
)


print()
print("High-demand traffic created successfully!")
print("Total trips:", len(trips))
print("Saved to:", output_file)