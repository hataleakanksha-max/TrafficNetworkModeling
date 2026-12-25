import xml.etree.ElementTree as ET


INPUT = "data/traffic/mixed_trips.xml"
OUTPUT = "data/traffic/best_closure_trips.xml"

CLOSED_EDGE = "23027929#3"


tree = ET.parse(INPUT)
root = tree.getroot()

new_root = ET.Element("routes")

removed = []
kept = 0


for trip in root.findall("trip"):

    trip_id = trip.get("id")
    from_edge = trip.get("from")
    to_edge = trip.get("to")

    # Remove trips whose origin or destination
    # is the road being closed.
    if from_edge == CLOSED_EDGE or to_edge == CLOSED_EDGE:
        removed.append(trip_id)
        continue

    # Create a completely clean trip.
    new_trip = ET.SubElement(new_root, "trip")

    new_trip.set("id", trip_id)
    new_trip.set("type", trip.get("type"))
    new_trip.set("from", from_edge)
    new_trip.set("to", to_edge)
    new_trip.set("depart", trip.get("depart"))

    kept += 1


new_tree = ET.ElementTree(new_root)

ET.indent(new_tree, space="    ")

new_tree.write(
    OUTPUT,
    encoding="UTF-8",
    xml_declaration=True
)


print()
print("=" * 60)
print("CLEAN CLOSURE DEMAND CREATED")
print("=" * 60)
print()

print("Original trips :", len(root.findall("trip")))
print("Closure trips  :", kept)
print("Removed trips  :", len(removed))

print()
print("Removed trip IDs:")

for trip_id in removed:
    print(" ", trip_id)

print()
print("Saved to:")
print(OUTPUT)