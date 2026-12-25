import xml.etree.ElementTree as ET
from pathlib import Path


def calculate_metrics(tripinfo_file: str):
    """
    Read a SUMO tripinfo XML file and calculate
    average simulation performance metrics.
    """

    filepath = Path(tripinfo_file)

    if not filepath.exists():
        raise FileNotFoundError(
            f"Tripinfo file not found: {filepath}"
        )

    root = ET.parse(filepath).getroot()
    trips = root.findall("tripinfo")

    if not trips:
        raise ValueError(
            f"No tripinfo records found in: {filepath}"
        )

    durations = [
        float(trip.get("duration", 0))
        for trip in trips
    ]

    waiting_times = [
        float(trip.get("waitingTime", 0))
        for trip in trips
    ]

    time_losses = [
        float(trip.get("timeLoss", 0))
        for trip in trips
    ]

    route_lengths = [
        float(trip.get("routeLength", 0))
        for trip in trips
    ]

    count = len(trips)

    return {
        "completed_trips": count,
        "average_travel_time_s": round(
            sum(durations) / count, 2
        ),
        "average_waiting_time_s": round(
            sum(waiting_times) / count, 2
        ),
        "average_time_loss_s": round(
            sum(time_losses) / count, 2
        ),
        "average_route_length_m": round(
            sum(route_lengths) / count, 2
        )
    }