from fastapi import APIRouter


router = APIRouter(
    prefix="/scenarios",
    tags=["Scenarios"]
)


SCENARIOS = [
    {
        "id": 0,
        "name": "Baseline",
        "description": "Normal synthetic traffic demand used as the reference scenario.",
        "network": "hadapsar_final.net.xml",
        "vehicles": 750,
        "trip_file": "mixed_trips.xml",
        "route_file": "mixed_routes.rou.xml",
        "result_file": "mixed_tripinfo.xml"
    },
    {
        "id": 1,
        "name": "Road Closure",
        "description": "Complete closure of a selected road segment.",
        "network": "best_closure.net.xml",
        "vehicles": 741,
        "trip_file": "best_closure_trips.xml",
        "route_file": "best_closure_routes.rou.xml",
        "result_file": "best_closure_tripinfo.xml"
    },
    {
        "id": 2,
        "name": "Increased Demand",
        "description": "Synthetic stress test with doubled traffic demand.",
        "network": "hadapsar_final.net.xml",
        "vehicles": 1500,
        "trip_file": "high_demand_trips.xml",
        "route_file": "high_demand_routes.rou.xml",
        "result_file": "high_demand_tripinfo.xml"
    },
    {
        "id": 3,
        "name": "Signal Timing",
        "description": "Traffic signal green phases reduced from 39 seconds to 30 seconds.",
        "network": "hadapsar_final.net.xml",
        "vehicles": 750,
        "trip_file": "mixed_trips.xml",
        "route_file": "mixed_routes.rou.xml",
        "result_file": "signal_timing_tripinfo.xml"
    },
    {
        "id": 4,
        "name": "Traffic Composition",
        "description": "Two-wheeler-heavy synthetic traffic composition.",
        "network": "hadapsar_final.net.xml",
        "vehicles": 750,
        "trip_file": "composition_trips_sorted.xml",
        "route_file": "composition_routes_sorted.rou.xml",
        "result_file": "composition_tripinfo.xml"
    }
]


@router.get("/")
def get_scenarios():
    return {
        "count": len(SCENARIOS),
        "scenarios": SCENARIOS
    }


@router.get("/{scenario_id}")
def get_scenario(scenario_id: int):

    for scenario in SCENARIOS:
        if scenario["id"] == scenario_id:
            return scenario

    return {
        "error": "Scenario not found"
    }