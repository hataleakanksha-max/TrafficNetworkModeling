import xml.etree.ElementTree as ET

input_files = [
    "data/traffic/motorcycle_trips.xml",
    "data/traffic/auto_trips.xml",
    "data/traffic/car_trips.xml",
    "data/traffic/bus_trips.xml",
    "data/traffic/truck_trips.xml",
]

output_file = "data/traffic/mixed_trips.xml"

print("Combining traffic demand files...")

trips = []

for file in input_files:

    print(f"Reading: {file}")

    tree = ET.parse(file)
    root = tree.getroot()

    for trip in root.findall("trip"):
        trips.append(trip)

print()
print("Trips before sorting:", len(trips))

# Sort all trips by departure time
trips.sort(key=lambda trip: float(trip.get("depart")))

root = ET.Element("routes")

for trip in trips:
    root.append(trip)

print("Trips after sorting :", len(trips))

tree = ET.ElementTree(root)

ET.indent(tree, space="    ")

tree.write(
    output_file,
    encoding="UTF-8",
    xml_declaration=True
)

print()
print("Mixed traffic demand created successfully!")
print("Saved to:", output_file)