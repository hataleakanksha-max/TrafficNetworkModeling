from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.api.scenarios import router as scenarios_router
from app.api.results import router as results_router
from app.api.simulation import router as simulation_router
from app.api.compare import router as compare_router


app = FastAPI(
    title="Indian Traffic Simulation Platform",
    description="High-fidelity road network modeling and traffic scenario simulation",
    version="1.0.0"
)


app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)


@app.get("/")
def root():
    return FileResponse("app/static/index.html")

@app.get("/network/roads")
def road_network():
    return FileResponse("network/hadapsar_roads.geojson")

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


app.include_router(scenarios_router)
app.include_router(results_router)
app.include_router(simulation_router)
app.include_router(compare_router)