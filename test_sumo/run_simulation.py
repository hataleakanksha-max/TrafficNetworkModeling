import traci

print("Starting SUMO...")

traci.start([
    "sumo-gui",
    "-c",
    "simulation.sumocfg"
])

print("SUMO started successfully!")

step = 0

while step < 100:
    traci.simulationStep()

    if "car0" in traci.vehicle.getIDList():
        speed = traci.vehicle.getSpeed("car0")
        position = traci.vehicle.getPosition("car0")

        print(
            f"Step: {step} | "
            f"Speed: {speed:.2f} m/s | "
            f"Position: ({position[0]:.2f}, {position[1]:.2f})"
        )

    step += 1

traci.close()

print("Simulation finished!")