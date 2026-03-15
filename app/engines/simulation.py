import random
import math
from typing import Dict


def monte_carlo(distribution: str, params: Dict[str, float], iterations: int) -> Dict[str, float]:
    xs = []
    for _ in range(iterations):
        if distribution == "normal":
            mu = float(params.get("mu", 0.0))
            sigma = float(params.get("sigma", 1.0))
            xs.append(random.gauss(mu, sigma))
        else:
            a = float(params.get("a", 0.0))
            b = float(params.get("b", 1.0))
            xs.append(random.uniform(a, b))
    n = len(xs) if xs else 1
    mean = sum(xs) / n
    var = sum((x - mean) ** 2 for x in xs) / n
    sd = math.sqrt(var)
    return {"mean": mean, "std": sd, "min": min(xs), "max": max(xs)}


def agent_based(agents: int, steps: int) -> Dict[str, float]:
    positions = [0 for _ in range(agents)]
    for _ in range(steps):
        for i in range(agents):
            positions[i] += random.choice([-1, 1])
    avg = sum(positions) / agents if agents else 0.0
    return {"avg_position": avg, "min_position": min(positions), "max_position": max(positions)}


class SimulationEngine:
    def load_data(self, source):
        return source

    def preprocess(self, data):
        return data

    def train(self, data):
        return {}

    def save_model(self, path: str):
        return True

    def simulate(self, typ: str, payload):
        if typ == "monte_carlo":
            d = payload.get("distribution", "normal")
            p = payload.get("params", {})
            it = int(payload.get("iterations", 1000))
            return monte_carlo(d, p, it)
        if typ == "agents":
            a = int(payload.get("agents", 10))
            s = int(payload.get("steps", 10))
            return agent_based(a, s)
        return {}

