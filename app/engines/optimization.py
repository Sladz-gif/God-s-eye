from typing import List, Tuple


def solve_binary_lp(c: List[float], A: List[List[float]], b: List[float], weights: List[float] | None = None) -> Tuple[float, List[int]]:
    n = len(c)
    if n == 0:
        return 0.0, []
    best_obj = float("-inf")
    best_sel: List[int] = []
    limit = 1 << min(n, 20)
    for mask in range(limit):
        x = [(mask >> i) & 1 for i in range(n)]
        ok = True
        for row, bi in zip(A, b):
            s = 0.0
            for j in range(n):
                s += row[j] * x[j]
            if s > bi + 1e-9:
                ok = False
                break
        if not ok:
            continue
        obj = 0.0
        for j in range(n):
            w = weights[j] if weights and j < len(weights) else 1.0
            obj += w * c[j] * x[j]
        if obj > best_obj:
            best_obj = obj
            best_sel = [j for j in range(n) if x[j] == 1]
    if best_obj == float("-inf"):
        return 0.0, []
    return best_obj, best_sel


def solve_knapsack(values: List[float], weights: List[float], capacity: float) -> Tuple[float, List[int]]:
    n = len(values)
    best = 0.0
    best_sel: List[int] = []
    limit = 1 << min(n, 20)
    for mask in range(limit):
        w = 0.0
        v = 0.0
        sel = []
        for i in range(n):
            if (mask >> i) & 1:
                w += weights[i]
                v += values[i]
                sel.append(i)
        if w <= capacity and v > best:
            best = v
            best_sel = sel
    return best, best_sel


class DecisionOptimizationEngine:
    def load_data(self, source):
        return source

    def preprocess(self, data):
        return data

    def train(self, data):
        return {}

    def save_model(self, path: str):
        return True

    def optimize(self, problem: str, payload):
        if problem == "binary_lp":
            c = payload.get("c", [])
            A = payload.get("A", [])
            b = payload.get("b", [])
            w = payload.get("weights")
            obj, sel = solve_binary_lp(c, A, b, w)
            return {"objective": obj, "selection": sel, "method": problem}
        if problem == "knapsack":
            values = payload.get("values", [])
            ws = payload.get("weights", [])
            cap = payload.get("capacity", 0.0)
            obj, sel = solve_knapsack(values, ws, cap)
            return {"objective": obj, "selection": sel, "method": problem}
        return {"objective": 0.0, "selection": [], "method": problem}

