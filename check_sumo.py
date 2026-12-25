import os

print("SUMO_HOME =", os.environ.get("SUMO_HOME"))

import traci

print("TraCI imported successfully!")
print("TraCI version =", traci.__version__)