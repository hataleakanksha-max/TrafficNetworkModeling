from fastapi import APIRouter, HTTPException

from app.api.results import load_results


router = APIRouter(
    prefix="/compare",
    tags=["Comparison"]
)


@router.get("/")
def compare_scenarios():
    results = load_results()

    if not results:
        raise HTTPException(
            status_code=404,
            detail="No scenario results found."
        )

    baseline = next(
        (
            result
            for result in results
            if result["scenario"].lower() == "baseline"
        ),
        None
    )

    if baseline is None:
        raise HTTPException(
            status_code=404,
            detail="Baseline result not found."
        )

    comparisons = []

    for result in results:
        if result["scenario"].lower() == "baseline":
            continue

        comparisons.append({
            "scenario": result["scenario"],
            "completed_trips": result["completed_trips"],
            "average_travel_time_s": result["average_travel_time_s"],
            "average_waiting_time_s": result["average_waiting_time_s"],
            "average_time_loss_s": result["average_time_loss_s"],
            "average_route_length_m": result["average_route_length_m"],
            "travel_time_change_percent": result[
                "travel_time_change_percent"
            ],
            "waiting_time_change_percent": result[
                "waiting_time_change_percent"
            ],
            "time_loss_change_percent": result[
                "time_loss_change_percent"
            ],
            "route_length_change_percent": result[
                "route_length_change_percent"
            ]
        })

    return {
        "baseline": baseline,
        "comparisons": comparisons,
        "scenario_count": len(comparisons)
    }