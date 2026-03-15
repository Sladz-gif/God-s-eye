from typing import List, Tuple
import random
import math


def _euclidean(a: List[float], b: List[float]) -> float:
    s = 0.0
    for i in range(len(a)):
        d = a[i] - b[i]
        s += d * d
    return math.sqrt(s)


def kmeans(data: List[List[float]], k: int, max_iter: int = 100) -> Tuple[List[int], List[List[float]]]:
    if not data:
        return [], []
    centroids = random.sample(data, min(k, len(data)))
    for _ in range(max_iter):
        assignments = []
        for x in data:
            idx = 0
            best = float("inf")
            for i, c in enumerate(centroids):
                dist = _euclidean(x, c)
                if dist < best:
                    best = dist
                    idx = i
            assignments.append(idx)
        new_centroids = [[0.0 for _ in range(len(data[0]))] for _ in range(len(centroids))]
        counts = [0 for _ in range(len(centroids))]
        for x, idx in zip(data, assignments):
            counts[idx] += 1
            for j in range(len(x)):
                new_centroids[idx][j] += x[j]
        for i in range(len(new_centroids)):
            if counts[i] == 0:
                new_centroids[i] = random.choice(data)
            else:
                for j in range(len(new_centroids[i])):
                    new_centroids[i][j] /= counts[i]
        if all(_euclidean(a, b) < 1e-6 for a, b in zip(centroids, new_centroids)):
            centroids = new_centroids
            break
        centroids = new_centroids
    final_assignments = []
    for x in data:
        idx = 0
        best = float("inf")
        for i, c in enumerate(centroids):
            dist = _euclidean(x, c)
            if dist < best:
                best = dist
                idx = i
        final_assignments.append(idx)
    return final_assignments, centroids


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


class PatternDiscoveryEngine:
    def load_data(self, source):
        return source

    def preprocess(self, data):
        return data

    def train(self, data):
        return {}

    def save_model(self, path: str):
        return True

    def discover(self, method: str, payload):
        if method == "kmeans":
            data = payload.get("data", [])
            k = int(payload.get("k", 3))
            clusters, centroids = kmeans(data, k)
            return {"clusters": clusters, "centroids": centroids, "method": method}
        if method == "zscore":
            values = payload.get("values") or [sum(x) for x in payload.get("data", [])]
            zt = float(payload.get("z_threshold", 3.0))
            anomalies = zscore_anomalies(values, zt)
            return {"anomalies": anomalies, "method": method}
        return {"method": method}

