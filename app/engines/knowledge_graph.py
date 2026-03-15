from typing import Dict, List, Tuple, Set
from collections import defaultdict, deque


class SimpleGraph:
    def __init__(self):
        self.adj: Dict[str, Dict[str, Dict[str, float]]] = defaultdict(dict)

    def add_edge(self, src: str, dst: str, weight: float = 1.0):
        self.adj[src][dst] = {"weight": weight}
        if dst not in self.adj:
            self.adj[dst] = {}

    def neighbors(self, node: str) -> List[str]:
        return list(self.adj.get(node, {}).keys())

    def degree_centrality(self) -> Dict[str, float]:
        n = len(self.adj) if self.adj else 1
        res = {}
        for u in self.adj:
            res[u] = len(self.adj[u]) / (n - 1) if n > 1 else 0.0
        return res

    def shortest_path(self, start: str, target: str) -> List[str]:
        q = deque([start])
        prev: Dict[str, str] = {}
        seen: Set[str] = {start}
        while q:
            u = q.popleft()
            if u == target:
                break
            for v in self.adj.get(u, {}):
                if v not in seen:
                    seen.add(v)
                    prev[v] = u
                    q.append(v)
        if target not in seen:
            return []
        path = [target]
        while path[-1] != start:
            path.append(prev[path[-1]])
        path.reverse()
        return path

    def connected_components(self) -> List[List[str]]:
        seen: Set[str] = set()
        comps: List[List[str]] = []
        for u in self.adj:
            if u in seen:
                continue
            q = deque([u])
            comp = []
            seen.add(u)
            while q:
                x = q.popleft()
                comp.append(x)
                for v in self.adj.get(x, {}):
                    if v not in seen:
                        seen.add(v)
                        q.append(v)
            comps.append(comp)
        return comps


class KnowledgeGraphEngine:
    def __init__(self):
        self.graph = SimpleGraph()

    def load_data(self, source):
        return source

    def preprocess(self, data):
        return data

    def train(self, data):
        return {}

    def save_model(self, path: str):
        return True

    def construct(self, edges: List[Tuple[str, str, float]]):
        for s, d, w in edges:
            self.graph.add_edge(s, d, w)
        c = self.graph.degree_centrality()
        comps = self.graph.connected_components()
        return {"nodes": list(self.graph.adj.keys()), "centrality": c, "components": comps}

