import xml.etree.ElementTree as ET

INPUT = "data/traffic/mixed_trips.xml"
OUTPUT = "data/traffic/closure_trips_747.xml"

CLOSED_EDGE = "23027930#0"

tree = ET.parse(INPUT)
root = tree.getroot()

new_root = ET.Element("routes")

removed = []

for trip in root.findall("trip"):

    if trip.get("from") == CLOSED_EDGE or trip.get("to") == CLOSED_EDGE:
        removed.append(trip.get("id"))
        continue

    new_root.append(trip)

new_tree = ET.ElementTree(new_root)
ET.indent(new_tree, space="    ")
new_tree.write(
    OUTPUT,
    encoding="UTF-8",
    xml_declaration=True
)

print("Original trips :", len(root.findall("trip")))
print("Closure trips  :", len(new_root.findall("trip")))
print("Removed trips  :", len(removed))
print("Removed IDs    :", removed)
print("Saved to       :", OUTPUT)