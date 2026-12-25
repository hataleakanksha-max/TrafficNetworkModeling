import csv
from pathlib import Path

from fastapi import APIRouter, HTTPException


router = APIRouter(
    prefix="/results",
    tags=["Results"]
)


RESULTS_FILE = Path("data/traffic/scenario_results.csv")


def load_results():
    if not RESULTS_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Scenario results file not found."
        )

    results = []

    with open(RESULTS_FILE, "r", encoding="utf-8") as file:
        rows = csv.DictReader(file)

        for row in rows:
            results.append({
                "scenario": row["Scenario"],
                "completed_trips": int(row["Completed Trips"]),
                "average_travel_time_s": float(
                    row["Average Travel Time (s)"]
                ),
                "average_waiting_time_s": float(
                    row["Average Waiting Time (s)"]
                ),
                "average_time_loss_s": float(
                    row["Average Time Loss (s)"]
                ),
                "average_route_length_m": float(
                    row["Average Route Length (m)"]
                ),
                "travel_time_change_percent": float(
                    row["Travel Time Change (%)"]
                ),
                "waiting_time_change_percent": float(
                    row["Waiting Time Change (%)"]
                ),
                "time_loss_change_percent": float(
                    row["Time Loss Change (%)"]
                ),
                "route_length_change_percent": float(
                    row["Route Length Change (%)"]
                )
            })

    return results


@router.get("/")
def get_all_results():
    results = load_results()

    return {
        "count": len(results),
        "results": results
    }


@router.get("/{scenario_name}")
def get_scenario_result(scenario_name: str):

    results = load_results()

    for result in results:
        if result["scenario"].lower() == scenario_name.lower():
            return result

    raise HTTPException(
        status_code=404,
        detail=f"Scenario '{scenario_name}' not found."
    )