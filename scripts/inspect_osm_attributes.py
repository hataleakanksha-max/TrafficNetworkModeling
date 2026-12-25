import osmnx as ox


# --------------------------------------------------
# Load original OSM network
# --------------------------------------------------

file_path = "data/osm/hadapsar_drive.graphml"

print("Loading original OSM network...")

G = ox.io.load_graphml(file_path)

nodes, edges = ox.graph_to_gdfs(G)

print("OSM network loaded successfully!")


# --------------------------------------------------
# Basic information
# --------------------------------------------------

print("\n========== OSM EDGE SUMMARY ==========")

print("Total OSM edges:", len(edges))


# --------------------------------------------------
# Show available attributes
# --------------------------------------------------

print("\n========== AVAILABLE EDGE ATTRIBUTES ==========")

for column in edges.columns:
    print(column)


# --------------------------------------------------
# Lane information
# --------------------------------------------------

lanes_missing = edges["lanes"].isna().sum()

print("\n========== LANE INFORMATION ==========")

print("Edges with lane information    :", len(edges) - lanes_missing)
print("Edges with missing lane values :", lanes_missing)

print(
    "Lane information coverage      :",
    round((len(edges) - lanes_missing) / len(edges) * 100, 2),
    "%"
)


# --------------------------------------------------
# Speed information
# --------------------------------------------------

speed_missing = edges["maxspeed"].isna().sum()

print("\n========== SPEED INFORMATION ==========")

print("Edges with speed information    :", len(edges) - speed_missing)
print("Edges with missing speed values :", speed_missing)

print(
    "Speed information coverage     :",
    round((len(edges) - speed_missing) / len(edges) * 100, 2),
    "%"
)


# --------------------------------------------------
# Highway types
# --------------------------------------------------

print("\n========== OSM HIGHWAY TYPES ==========")

highway_counts = edges["highway"].value_counts(dropna=False)

for highway_type, count in highway_counts.items():

    print(f"{highway_type}: {count}")


# --------------------------------------------------
# Sample edges with missing lanes
# --------------------------------------------------

print("\n========== SAMPLE EDGES WITH MISSING LANES ==========")

missing_lane_edges = edges[edges["lanes"].isna()]

if len(missing_lane_edges) > 0:

    columns_to_show = [
        column
        for column in ["highway", "maxspeed", "oneway"]
        if column in missing_lane_edges.columns
    ]

    print(
        missing_lane_edges[columns_to_show]
        .head(10)
        .to_string()
    )

else:

    print("No missing lane values found.")


# --------------------------------------------------
# Sample edges with missing speed
# --------------------------------------------------

print("\n========== SAMPLE EDGES WITH MISSING SPEED ==========")

missing_speed_edges = edges[edges["maxspeed"].isna()]

if len(missing_speed_edges) > 0:

    columns_to_show = [
        column
        for column in ["highway", "lanes", "oneway"]
        if column in missing_speed_edges.columns
    ]

    print(
        missing_speed_edges[columns_to_show]
        .head(10)
        .to_string()
    )

else:

    print("No missing speed values found.")


print("\n========================================")
print("OSM attribute inspection completed!")
print("========================================")