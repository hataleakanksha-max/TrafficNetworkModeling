import xml.etree.ElementTree as ET
import os


INPUT = "network/hadapsar_final.net.xml"
OUTPUT = "network/lane_reduction.net.xml"

TARGET_EDGE = "23027929#3"


tree = ET.parse(INPUT)
root = tree.getroot()


# Find the target edge
target_found = False

for edge in root.findall("edge"):

    if edge.get("id") == TARGET_EDGE:

        target_found = True

        lanes = edge.findall("lane")

        print("Target edge found:", TARGET_EDGE)
        print("Original lanes:", len(lanes))

        if len(lanes) != 3:
            raise ValueError(
                f"Expected 3 lanes, found {len(lanes)}"
            )

        # Remove the last lane
        edge.remove(lanes[-1])

        print("New lanes:", len(edge.findall("lane")))

        break


if not target_found:
    raise ValueError(
        f"Edge {TARGET_EDGE} not found in network."
    )


# Save modified network
os.makedirs(
    os.path.dirname(OUTPUT),
    exist_ok=True
)

tree.write(
    OUTPUT,
    encoding="UTF-8",
    xml_declaration=True
)


print()
print("Lane reduction network created!")
print("Saved to:", OUTPUT)