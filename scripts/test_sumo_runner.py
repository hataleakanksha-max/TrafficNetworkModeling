from app.simulation.sumo_runner import run_simulation


config = "data/traffic/composition_simulation.sumocfg"

result = run_simulation(config)


print("=" * 70)
print("SUMO RUNNER TEST")
print("=" * 70)

print("\nReturn code:", result["return_code"])
print("Success:", result["success"])

print("\nSUMO OUTPUT:")
print(result["stdout"])

if result["stderr"]:
    print("\nSUMO WARNINGS / ERRORS:")
    print(result["stderr"])