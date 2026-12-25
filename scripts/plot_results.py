import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


INPUT_FILE = Path("data/traffic/scenario_results.csv")
OUTPUT_DIR = Path("results")

OUTPUT_DIR.mkdir(exist_ok=True)


# Read results
df = pd.read_csv(INPUT_FILE)


# ---------------------------------------------------------
# 1. Average Travel Time
# ---------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.bar(
    df["Scenario"],
    df["Average Travel Time (s)"]
)

plt.xlabel("Scenario")
plt.ylabel("Average Travel Time (seconds)")
plt.title("Average Travel Time by Scenario")

plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "average_travel_time.png",
    dpi=300
)

plt.close()


# ---------------------------------------------------------
# 2. Average Waiting Time
# ---------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.bar(
    df["Scenario"],
    df["Average Waiting Time (s)"]
)

plt.xlabel("Scenario")
plt.ylabel("Average Waiting Time (seconds)")
plt.title("Average Waiting Time by Scenario")

plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "average_waiting_time.png",
    dpi=300
)

plt.close()


# ---------------------------------------------------------
# 3. Average Time Loss
# ---------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.bar(
    df["Scenario"],
    df["Average Time Loss (s)"]
)

plt.xlabel("Scenario")
plt.ylabel("Average Time Loss (seconds)")
plt.title("Average Time Loss by Scenario")

plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "average_time_loss.png",
    dpi=300
)

plt.close()


# ---------------------------------------------------------
# 4. Percentage Change from Baseline
# ---------------------------------------------------------

plt.figure(figsize=(12, 7))

x = range(len(df))

plt.plot(
    x,
    df["Travel Time Change (%)"],
    marker="o",
    label="Travel Time"
)

plt.plot(
    x,
    df["Waiting Time Change (%)"],
    marker="o",
    label="Waiting Time"
)

plt.plot(
    x,
    df["Time Loss Change (%)"],
    marker="o",
    label="Time Loss"
)

plt.xticks(
    list(x),
    df["Scenario"],
    rotation=20
)

plt.axhline(0, linewidth=1)

plt.xlabel("Scenario")
plt.ylabel("Change from Baseline (%)")
plt.title("Scenario Performance Change from Baseline")

plt.legend()
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "scenario_percentage_change.png",
    dpi=300
)

plt.close()


print("=" * 70)
print("RESULT GRAPHS GENERATED")
print("=" * 70)

print("\nFiles created:")

for file in OUTPUT_DIR.glob("*.png"):
    print(file)

print("\nGraph generation completed successfully.")