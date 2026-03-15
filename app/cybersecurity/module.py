from typing import List, Dict
from collections import defaultdict, deque
import random
import math


def zscore_anomalies(values: List[float], threshold: float = 3.0) -> List[int]:
    if not values:
        return []
    n = len(values)
    m = sum(values) / n
    var = sum((x - m) ** 2 for x in values) / n
    sd = math.sqrt(var) if var > 0 else 0.0
    if sd == 0.0:
        return []
    res = []
    for i, x in enumerate(values):
        z = (x - m) / sd
        if abs(z) >= threshold:
            res.append(i)
    return res


class AttackGraph:
    def __init__(self):
        self.adj: Dict[str, Dict[str, Dict[str, float]]] = defaultdict(dict)

    def add_edge(self, src: str, dst: str, prob: float, impact: float):
        self.adj[src][dst] = {"prob": prob, "impact": impact}
        if dst not in self.adj:
            self.adj[dst] = {}

    def paths(self, start: str, target: str, max_len: int = 6) -> List[List[str]]:
        res = []
        q = deque([(start, [start])])
        while q:
            node, path = q.popleft()
            if len(path) > max_len:
                continue
            if node == target and len(path) > 1:
                res.append(path)
            for nxt in self.adj.get(node, {}):
                if nxt in path:
                    continue
                q.append((nxt, path + [nxt]))
        return res

    def simulate(self, start: str, target: str, iterations: int = 1000) -> Dict[str, float]:
        success = 0
        impact_sum = 0.0
        for _ in range(iterations):
            node = start
            visited = set([start])
            while True:
                outs = list(self.adj.get(node, {}).items())
                if not outs:
                    break
                chosen = []
                for v, attrs in outs:
                    if random.random() <= attrs["prob"]:
                        chosen.append((v, attrs))
                if not chosen:
                    break
                v, attrs = random.choice(chosen)
                impact_sum += attrs["impact"]
                node = v
                if node == target:
                    success += 1
                    break
                if node in visited:
                    break
                visited.add(node)
        return {"success_prob": success / iterations if iterations else 0.0, "avg_impact": impact_sum / iterations if iterations else 0.0}


class CyberSecurityModule:
    def __init__(self):
        self.attack_graph = AttackGraph()

    def anomalies(self, values: List[float], z_threshold: float) -> List[int]:
        return zscore_anomalies(values, z_threshold)

    def build_attack_graph(self, edges: List[Dict]):
        for e in edges:
            self.attack_graph.add_edge(e["src"], e["dst"], float(e.get("prob", 0.5)), float(e.get("impact", 1.0)))
        return True

    def simulate_attack(self, start: str, target: str, iterations: int) -> Dict[str, float]:
        return self.attack_graph.simulate(start, target, iterations)

