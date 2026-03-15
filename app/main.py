from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.schemas import PredictRequest, PredictResponse, PatternRequest, PatternResponse, SimulationRequest, SimulationResponse, OptimizeRequest, OptimizeResponse, CyberAnomalyRequest, AttackSimRequest, AttackSimResponse
from app.engines.prediction import PredictionEngine
from app.engines.pattern import PatternDiscoveryEngine
from app.engines.simulation import SimulationEngine
from app.engines.optimization import DecisionOptimizationEngine
from app.cybersecurity.module import CyberSecurityModule

app = FastAPI(title="Universal Intelligence Engine")

prediction_engine = PredictionEngine()
pattern_engine = PatternDiscoveryEngine()
simulation_engine = SimulationEngine()
optimization_engine = DecisionOptimizationEngine()
cyber_module = CyberSecurityModule()


@app.get("/")
async def index():
    return {
        "name": "Universal Intelligence Engine",
        "docs": "/docs",
        "health": "/health",
        "endpoints": {
            "predict": "/predict",
            "discover_patterns": "/discover_patterns",
            "simulate": "/simulate",
            "optimize": "/optimize",
            "cyber_anomalies": "/cyber/anomalies",
            "cyber_attack_sim": "/cyber/attack_sim",
        },
    }

@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictResponse)
async def predict(req: PredictRequest):
    preds = prediction_engine.predict(req.engine, req.time_series, req.horizon, req.window)
    return PredictResponse(predictions=preds, engine=req.engine)


@app.post("/discover_patterns", response_model=PatternResponse)
async def discover(req: PatternRequest):
    if req.method == "kmeans":
        out = pattern_engine.discover("kmeans", {"data": req.data, "k": req.k})
        return PatternResponse(clusters=out["clusters"], centroids=out["centroids"], method="kmeans")
    out = pattern_engine.discover("zscore", {"values": [sum(x) for x in req.data], "z_threshold": req.z_threshold})
    return PatternResponse(anomalies=out["anomalies"], method="zscore")


@app.post("/simulate", response_model=SimulationResponse)
async def simulate(req: SimulationRequest):
    if req.type == "monte_carlo" and req.monte_carlo:
        r = simulation_engine.simulate("monte_carlo", {"distribution": req.monte_carlo.distribution, "params": req.monte_carlo.params, "iterations": req.monte_carlo.iterations})
        return SimulationResponse(results=r, type="monte_carlo")
    if req.type == "agents" and req.agents:
        r = simulation_engine.simulate("agents", {"agents": req.agents.agents, "steps": req.agents.steps})
        return SimulationResponse(results=r, type="agents")
    return JSONResponse(status_code=400, content={"detail": "invalid simulation request"})


@app.post("/optimize", response_model=OptimizeResponse)
async def optimize(req: OptimizeRequest):
    if req.problem == "binary_lp" and req.binary_lp:
        o = optimization_engine.optimize("binary_lp", {"c": req.binary_lp.c, "A": req.binary_lp.A, "b": req.binary_lp.b, "weights": req.binary_lp.weights})
        return OptimizeResponse(objective=o["objective"], selection=o["selection"], method="binary_lp")
    if req.problem == "knapsack" and req.knapsack:
        o = optimization_engine.optimize("knapsack", {"values": req.knapsack.values, "weights": req.knapsack.weights, "capacity": req.knapsack.capacity})
        return OptimizeResponse(objective=o["objective"], selection=o["selection"], method="knapsack")
    return JSONResponse(status_code=400, content={"detail": "invalid optimization request"})


@app.post("/cyber/anomalies")
async def cyber_anomalies(req: CyberAnomalyRequest):
    idxs = cyber_module.anomalies(req.values, req.z_threshold)
    return {"anomalies": idxs}


@app.post("/cyber/attack_sim", response_model=AttackSimResponse)
async def cyber_attack_sim(req: AttackSimRequest):
    cyber_module.build_attack_graph([{"src": e.src, "dst": e.dst, "prob": e.prob, "impact": e.impact} for e in req.edges])
    r = cyber_module.simulate_attack(req.start, req.target, req.iterations)
    return AttackSimResponse(success_prob=r["success_prob"], avg_impact=r["avg_impact"], paths_checked=0)
