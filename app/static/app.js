let scenarios = [];
let selectedScenario = null;
let roadLayers = null;

/* ---------- LOAD SCENARIOS ---------- */

async function loadScenarios() {

    const container = document.getElementById("scenario-container");

    try {

        const response = await fetch("/scenarios/");

        if (!response.ok) {
            throw new Error("Unable to load scenarios");
        }

        const data = await response.json();

        scenarios = data.scenarios;

        container.innerHTML = "";

        scenarios.forEach((scenario) => {

            const card = document.createElement("div");

            card.className = "scenario-card";

            card.innerHTML = `
                <span class="scenario-number">
                    SCENARIO ${scenario.id}
                </span>

                <h3>${scenario.name}</h3>

                <p>
                    ${scenario.description}
                </p>

                <span class="vehicle-count">
                    ${scenario.vehicles} generated vehicles
                </span>
            `;

            card.addEventListener("click", () => {
                selectScenario(scenario, card);
            });

            container.appendChild(card);
        });

    } catch (error) {

        container.innerHTML = `
            <div class="loading">
                Unable to connect to the backend.
                Make sure FastAPI is running.
            </div>
        `;

        console.error(error);
    }
}


/* ---------- SELECT SCENARIO ---------- */

function selectScenario(scenario, card) {

    selectedScenario = scenario;

    document.querySelectorAll(".scenario-card")
        .forEach((item) => {
            item.classList.remove("selected");
        });

    card.classList.add("selected");

    document.getElementById("simulation-section")
        .classList.remove("hidden");

    document.getElementById("selected-scenario")
        .textContent = scenario.name;

    document.getElementById("selected-description")
        .textContent = scenario.description;
    
    const scenarioIndicator =
        document.getElementById("scenario-indicator");

    if (scenario.name === "Increased Demand") {
        scenarioIndicator.textContent =
            "HIGH DEMAND — 1,500 generated vehicles — Synthetic stress-test scenario";
    }
    else if (scenario.name.toLowerCase().includes("signal")) {
        scenarioIndicator.textContent =
            "SIGNAL TIMING — Modified signal phases — SUMO scenario";
    }
    else if (scenario.name.toLowerCase().includes("closure")) {
        scenarioIndicator.textContent =
            "ROAD CLOSURE — 1 road segment closed — SUMO scenario";
    }
    else if (scenario.name.toLowerCase().includes("composition")) {
        scenarioIndicator.textContent =
            "TRAFFIC COMPOSITION — 50% motorcycles, 20% auto, 14.9% cars, 5.1% buses, 10% trucks";
    }
    else {
        scenarioIndicator.textContent =
            "Normal simulation demand";
    }

    document.getElementById("run-button")
        .disabled = false;

    document.getElementById("results-section")
        .classList.add("hidden");

    document.getElementById("comparison-section")
        .classList.add("hidden");
        
    updateRoadHighlight();
}

/* ---------- UPDATE ROAD SCENARIO HIGHLIGHT ---------- */

function updateRoadHighlight() {

    if (!roadLayers) {
        return;
    }

    roadLayers.eachLayer((layer) => {

        const feature = layer.feature;
        const properties = feature.properties;
        const roadType = properties.road_type;

        // Road Closure scenario
        if (
            selectedScenario &&
            selectedScenario.name === "Road Closure" &&
            properties.edge_id === "23027929#3"
        ) {
            layer.setStyle({
                color: "#dc2626",
                weight: 8,
                opacity: 1
            });

            return;
        }

        // Restore normal road styling
        if (roadType === "highway.tertiary") {
            layer.setStyle({
                color: "#d97706",
                weight: 5,
                opacity: 0.9
            });
        }
        else if (roadType === "highway.residential") {
            layer.setStyle({
                color: "#2563eb",
                weight: 3,
                opacity: 0.8
            });
        }
        else if (roadType === "highway.service") {
            layer.setStyle({
                color: "#64748b",
                weight: 2,
                opacity: 0.7
            });
        }
        else {
            layer.setStyle({
                color: "#7c3aed",
                weight: 3,
                opacity: 0.8
            });
        }
    });
}

/* ---------- RUN SIMULATION ---------- */

async function runSimulation() {

    if (!selectedScenario) {
        return;
    }

    const button = document.getElementById("run-button");

    button.disabled = true;
    button.textContent = "Running SUMO...";

    try {

        const response = await fetch(
            `/simulate/${getScenarioKey(selectedScenario.name)}`,
            {
                method: "POST"
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Simulation failed"
            );
        }

        displayResults(data);

        await loadComparison();

    } catch (error) {

        alert("Simulation failed: " + error.message);

        console.error(error);

    } finally {

        button.disabled = false;
        button.textContent = "Run Simulation";
    }
}


/* ---------- SCENARIO NAME → API KEY ---------- */

function getScenarioKey(name) {

    const mapping = {
        "Baseline": "baseline",
        "Road Closure": "road_closure",
        "Increased Demand": "increased_demand",
        "Signal Timing": "signal_timing",
        "Traffic Composition": "traffic_composition"
    };

    return mapping[name];
}


/* ---------- DISPLAY RESULTS ---------- */

function displayResults(data) {

    const metrics = data.metrics;

    document.getElementById("results-section")
        .classList.remove("hidden");

    document.getElementById("result-message")
        .textContent =
        `${data.scenario} simulation completed successfully.`;

    document.getElementById("completed-trips")
        .textContent = metrics.completed_trips;

    document.getElementById("travel-time")
        .textContent = metrics.average_travel_time_s;

    document.getElementById("waiting-time")
        .textContent = metrics.average_waiting_time_s;

    document.getElementById("time-loss")
        .textContent = metrics.average_time_loss_s;

    document.getElementById("route-length")
        .textContent = metrics.average_route_length_m;

    updateImpactSummary(data);

    document.getElementById("results-section")
        .scrollIntoView({
            behavior: "smooth"
        });
}

/* ---------- SCENARIO IMPACT SUMMARY ---------- */

function updateImpactSummary(data) {

    const message = document.getElementById("impact-message");

    if (!message) {
        return;
    }

    const scenario =
        selectedScenario ? selectedScenario.name : data.scenario;

    if (scenario === "Baseline") {
        message.textContent =
            "Baseline scenario — used as the reference for comparing other traffic scenarios.";
        return;
    }

    const comparisonsResponse =
        fetch("/compare/")
            .then(response => response.json())
            .then(result => {

                const comparison = result.comparisons.find(
                    item => item.scenario === scenario
                );

                if (!comparison) {
                    message.textContent =
                        "Comparison data is not available for this scenario.";
                    return;
                }

                const changes = [
                    {
                        name: "travel time",
                        value: comparison.travel_time_change_percent
                    },
                    {
                        name: "waiting time",
                        value: comparison.waiting_time_change_percent
                    },
                    {
                        name: "time loss",
                        value: comparison.time_loss_change_percent
                    },
                    {
                        name: "route length",
                        value: comparison.route_length_change_percent
                    }
                ];

                const largestImpact = changes.reduce(
                    (largest, current) =>
                        Math.abs(current.value) > Math.abs(largest.value)
                            ? current
                            : largest
                );

                const sign =
                    largestImpact.value > 0 ? "increased" :
                    largestImpact.value < 0 ? "decreased" :
                    "remained unchanged";

                message.textContent =
                    `${largestImpact.name.charAt(0).toUpperCase() +
                    largestImpact.name.slice(1)} ${sign} by ` +
                    `${Math.abs(largestImpact.value)}% compared with the baseline.`;
            })
            .catch(error => {
                console.error(error);

                message.textContent =
                    "Unable to load scenario impact information.";
            });
}

/* ---------- LOAD COMPARISON ---------- */

async function loadComparison() {

    try {

        const response = await fetch("/compare/");

        if (!response.ok) {
            throw new Error("Unable to load comparison");
        }

        const data = await response.json();

        const container =
            document.getElementById("comparison-container");

        container.innerHTML = "";

        data.comparisons.forEach((scenario) => {

            const card = document.createElement("div");

            card.className = "comparison-card";

            card.innerHTML = `
                <span>${scenario.scenario}</span>

                <div class="comparison-grid">

                    <div>
                        <span>Travel Time</span>
                        <strong class="${getChangeClass(scenario.travel_time_change_percent)}">
                            ${formatPercent(scenario.travel_time_change_percent)}
                        </strong>
                    </div>

                    <div>
                        <span>Waiting Time</span>
                        <strong class="${getChangeClass(scenario.waiting_time_change_percent)}">
                            ${formatPercent(scenario.waiting_time_change_percent)}
                        </strong>
                    </div>

                    <div>
                        <span>Time Loss</span>
                        <strong class="${getChangeClass(scenario.time_loss_change_percent)}">
                            ${formatPercent(scenario.time_loss_change_percent)}
                        </strong>
                    </div>

                    <div>
                        <span>Route Length</span>
                        <strong class="${getChangeClass(scenario.route_length_change_percent)}">
                            ${formatPercent(scenario.route_length_change_percent)}
                        </strong>
                    </div>

                </div>
            `;

            container.appendChild(card);
        });

        document.getElementById("comparison-section")
            .classList.remove("hidden");

        drawScenarioChart(data.comparisons);
        drawNormalScenarioChart(data.comparisons);

    } catch (error) {

        console.error(error);
    }
}

/* ---------- SCENARIO PERFORMANCE CHART ---------- */

function drawScenarioChart(comparisons) {

    const canvas = document.getElementById("scenario-chart");

    if (!canvas) {
        return;
    }

    document.getElementById("charts-section")
        .classList.remove("hidden");

    const labels = comparisons.map(
        scenario => scenario.scenario
    );

    const travelTime = comparisons.map(
        scenario => scenario.travel_time_change_percent
    );

    const waitingTime = comparisons.map(
        scenario => scenario.waiting_time_change_percent
    );

    const timeLoss = comparisons.map(
        scenario => scenario.time_loss_change_percent
    );

    if (window.scenarioChart) {
        window.scenarioChart.destroy();
    }

    window.scenarioChart = new Chart(canvas, {

        type: "bar",

        data: {
            labels: labels,

            datasets: [
                {
                    label: "Travel Time Change (%)",
                    data: travelTime
                },
                {
                    label: "Waiting Time Change (%)",
                    data: waitingTime
                },
                {
                    label: "Time Loss Change (%)",
                    data: timeLoss
                }
            ]
        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {
                legend: {
                    position: "top"
                }
            },

            scales: {
                y: {
                    beginAtZero: true,

                    title: {
                        display: true,
                        text: "Change from Baseline (%)"
                    }
                },

                x: {
                    title: {
                        display: true,
                        text: "Simulation Scenario"
                    }
                }
            }
        }
    });
}

/* ---------- NORMAL-RANGE SCENARIO CHART ---------- */

function drawNormalScenarioChart(comparisons) {

    const canvas = document.getElementById("normal-scenario-chart");

    if (!canvas) {
        return;
    }

    const normalScenarios = comparisons.filter(
        scenario =>
            scenario.scenario !== "Increased Demand"
    );

    const labels = normalScenarios.map(
        scenario => scenario.scenario
    );

    const travelTime = normalScenarios.map(
        scenario => scenario.travel_time_change_percent
    );

    const waitingTime = normalScenarios.map(
        scenario => scenario.waiting_time_change_percent
    );

    const timeLoss = normalScenarios.map(
        scenario => scenario.time_loss_change_percent
    );

    if (window.normalScenarioChart) {
        window.normalScenarioChart.destroy();
    }

    window.normalScenarioChart = new Chart(canvas, {

        type: "bar",

        data: {
            labels: labels,

            datasets: [
                {
                    label: "Travel Time Change (%)",
                    data: travelTime
                },
                {
                    label: "Waiting Time Change (%)",
                    data: waitingTime
                },
                {
                    label: "Time Loss Change (%)",
                    data: timeLoss
                }
            ]
        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {
                legend: {
                    position: "top"
                }
            },

            scales: {

                y: {
                    beginAtZero: true,

                    title: {
                        display: true,
                        text: "Change from Baseline (%)"
                    }
                },

                x: {
                    title: {
                        display: true,
                        text: "Simulation Scenario"
                    }
                }
            }
        }
    });
}

/* ---------- FORMAT PERCENTAGE ---------- */

function formatPercent(value) {

    if (value > 0) {
        return "+" + value + "%";
    }

    return value + "%";
}

function getChangeClass(value) {
    if (value > 0) return "change-positive";
    if (value < 0) return "change-negative";
    return "change-neutral";
}

// Initialize Hadapsar road network map

const roadMap = L.map("road-map").setView([18.509, 73.916], 15);

L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution: "&copy; OpenStreetMap contributors"
}).addTo(roadMap);

fetch("/network/roads")
    .then(response => response.json())
    .then(data => {

        const roads = L.geoJSON(data, {
            style: function (feature) {

                const roadType = feature.properties.road_type;

                if (roadType === "highway.tertiary") {
                    return {
                        color: "#d97706",
                        weight: 5,
                        opacity: 0.9
                    };
                }

                if (roadType === "highway.residential") {
                    return {
                        color: "#2563eb",
                        weight: 3,
                        opacity: 0.8
                    };
                }

                if (roadType === "highway.service") {
                    return {
                        color: "#64748b",
                        weight: 2,
                        opacity: 0.7
                    };
                }

                return {
                    color: "#7c3aed",
                    weight: 3,
                    opacity: 0.8
                };
            },


            onEachFeature: function (feature, layer) {

                const properties = feature.properties;

                layer.on("click", function () {

                    const isClosed =
                        selectedScenario &&
                        selectedScenario.name === "Road Closure" &&
                        properties.edge_id === "23027929#3";

                    const statusText = isClosed
                        ? "CLOSED IN THIS SCENARIO"
                        : "Normal";

                    const statusColor = isClosed
                        ? "#dc2626"
                        : "#16805c";

                    const popupContent = `
                        <div style="min-width: 220px;">

                            <strong>Road Segment</strong>

                            <hr>

                            <b>Edge ID:</b> ${properties.edge_id}<br>
                            <b>Road Type:</b> ${properties.road_type}<br>
                            <b>Lanes:</b> ${properties.lanes}<br>
                            <b>Speed:</b> ${properties.speed_mps} m/s<br>
                            <b>Length:</b> ${properties.length_m} m<br>

                            <div style="
                                margin-top: 8px;
                                padding-top: 7px;
                                border-top: 1px solid #ddd;
                            ">
                            <b>Status:</b>
                                <span style="
                                    color: ${statusColor};
                                    font-weight: 700;
                                ">
                                    ${statusText}
                                </span>
                            </div>

                        </div>
                    `;

                    layer.bindPopup(popupContent).openPopup();
                });
            }

        }).addTo(roadMap);

        roadLayers = roads;

        roadMap.fitBounds(roads.getBounds());
        // Road type legend

        const legend = L.control({ position: "bottomright" });

        legend.onAdd = function () {

            const div = L.DomUtil.create("div", "map-legend");

            div.innerHTML = `
                <strong>ROAD TYPES</strong>

                <div>
                    <span class="legend-line tertiary"></span>
                    Tertiary
                </div>

                <div>
                    <span class="legend-line residential"></span>
                    Residential
                </div>

                <div>
                    <span class="legend-line service"></span>
                    Service
                </div>

                <div>
                    <span class="legend-line other"></span>
                    Other
                </div>
            `;

            return div;
        };

        legend.addTo(roadMap);      
    })
    .catch(error => {
        console.error("Error loading road network:", error);
    });


/* ---------- START APPLICATION ---------- */

loadScenarios();