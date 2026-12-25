import json
from pathlib import Path

import sumolib
from pyproj import Transformer


# --------------------------------------------------
# PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SUMO_NETWORK = PROJECT_ROOT / "network" / "hadapsar_final.net.xml"
OUTPUT_FILE = PROJECT_ROOT / "network" / "hadapsar_roads.geojson"


# --------------------------------------------------
# LOAD SUMO NETWORK
# --------------------------------------------------

print("=" * 70)
print("SUMO NETWORK → GEOJSON")
print("=" * 70)

print("\nLoading network:")
print(SUMO_NETWORK)

net = sumolib.net.readNet(str(SUMO_NETWORK))

print("Network loaded successfully.")
print("Total edges:", len(net.getEdges()))


# --------------------------------------------------
# COORDINATE TRANSFORMATION
# --------------------------------------------------

# SUMO network was created using UTM Zone 43N / WGS84.
# EPSG:32643 = WGS84 / UTM Zone 43N
# EPSG:4326 = WGS84 latitude/longitude.

transformer = Transformer.from_crs(
    "EPSG:32643",
    "EPSG:4326",
    always_xy=True
)


# SUMO's internal coordinates contain a net offset.
# To recover the original projected UTM coordinates:
# UTM_X = SUMO_X - netOffset_X
# UTM_Y = SUMO_Y - netOffset_Y

offset_x = -384190.45
offset_y = -2045130.47


# --------------------------------------------------
# CREATE GEOJSON FEATURES
# --------------------------------------------------

features = []

normal_edges = 0

for edge in net.getEdges():

    shape = edge.getShape()

    if len(shape) < 2:
        continue

    coordinates = []

    for x, y in shape:

        # Recover UTM coordinates
        utm_x = x - offset_x
        utm_y = y - offset_y

        # Convert UTM → longitude/latitude
        longitude, latitude = transformer.transform(
            utm_x,
            utm_y
        )

        coordinates.append([
            longitude,
            latitude
        ])

    features.append({
        "type": "Feature",
        "properties": {
            "edge_id": edge.getID(),
            "road_type": edge.getType(),
            "lanes": len(edge.getLanes()),
            "speed_mps": round(edge.getSpeed(), 2),
            "length_m": round(edge.getLength(), 2)
        },
        "geometry": {
            "type": "LineString",
            "coordinates": coordinates
        }
    })

    normal_edges += 1


# --------------------------------------------------
# CREATE GEOJSON
# --------------------------------------------------

geojson = {
    "type": "FeatureCollection",
    "features": features
}


# --------------------------------------------------
# SAVE
# --------------------------------------------------

with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        geojson,
        file,
        indent=2
    )


# --------------------------------------------------
# SUMMARY
# --------------------------------------------------

print("\n" + "=" * 70)
print("EXPORT COMPLETED")
print("=" * 70)

print("Normal road edges:", normal_edges)
print("GeoJSON features:", len(features))
print("Output file:", OUTPUT_FILE)

if features:

    first_coordinates = (
        features[0]["geometry"]["coordinates"][0]
    )

    print("\nFirst coordinate:")
    print("Longitude:", first_coordinates[0])
    print("Latitude :", first_coordinates[1])

print("\nGeoJSON created successfully!")