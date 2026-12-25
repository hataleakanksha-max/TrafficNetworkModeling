from pathlib import Path

from fastapi import APIRouter, HTTPException

from app.simulation.sumo_runner import run_simulation
from app.analysis.metrics import calculate_metrics


router = APIRouter(
    prefix="/simulate",
    tags=["Simulation"]
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]


AVAILABLE_CONFIGS = {
    "baseline": {
        "config": "data/traffic/mixed_simulation.sumocfg",
        "result": "data/traffic/mixed_tripinfo.xml"
    },

    "road_closure": {
        "config": "data/traffic/best_closure_simulation.sumocfg",
        "result": "data/traffic/best_closure_tripinfo.xml"
    },

    "increased_demand": {
        "config": "data/traffic/high_demand_simulation.sumocfg",
        "result": "data/traffic/high_demand_tripinfo.xml"
    },

    "signal_timing": {
        "config": "data/traffic/signal_timing_simulation.sumocfg",
        "result": "data/traffic/signal_timing_tripinfo.xml"
    },

    "traffic_composition": {
        "config": "data/traffic/composition_simulation.sumocfg",
        "result": "data/traffic/composition_tripinfo.xml"
    }
}


@router.get("/available")
def available_simulations():

    return {
        "count": len(AVAILABLE_CONFIGS),
        "simulations": list(AVAILABLE_CONFIGS.keys())
    }


@router.post("/{scenario_name}")
def simulate(scenario_name: str):

    scenario_name = scenario_name.lower()

    if scenario_name not in AVAILABLE_CONFIGS:
        raise HTTPException(
            status_code=404,
            detail=f"Simulation scenario '{scenario_name}' not found."
        )

    scenario = AVAILABLE_CONFIGS[scenario_name]

    config_file = scenario["config"]
    result_file = PROJECT_ROOT / scenario["result"]

    try:

        simulation_result = run_simulation(config_file)

        if not simulation_result["success"]:
            raise HTTPException(
                status_code=500,
                detail={
                    "message": "SUMO simulation failed.",
                    "output": simulation_result["stderr"]
                }
            )

        metrics = calculate_metrics(result_file)

        return {
            "scenario": scenario_name,
            "success": True,
            "return_code": simulation_result["return_code"],
            "message": "SUMO simulation completed successfully.",
            "metrics": metrics
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )