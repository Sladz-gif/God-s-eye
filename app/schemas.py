from pydantic import BaseModel, Field, validator
from typing import List, Dict, Optional, Literal


class PredictRequest(BaseModel):
    engine: Literal["naive", "moving_average"]
    time_series: List[float] = Field(default_factory=list)
    horizon: int = 1
    window: int = 3

    @validator("horizon")
    def v_h(cls, v):
        if v < 1:
            raise ValueError("horizon must be >= 1")
        return v

    @validator("window")
    def v_w(cls, v):
        if v < 1:
            raise ValueError("window must be >= 1")
        return v


class PredictResponse(BaseModel):
    predictions: List[float]
    engine: str


class PatternRequest(BaseModel):
    method: Literal["kmeans", "zscore"]
    data: List[List[float]] = Field(default_factory=list)
    k: int = 3
    z_threshold: float = 3.0

    @validator("k")
    def v_k(cls, v):
        if v < 1:
            raise ValueError("k must be >= 1")
        return v

    @validator("data")
    def v_data(cls, v):
        for row in v:
            if not isinstance(row, list) or len(row) == 0:
                raise ValueError("each data row must be a non-empty list of floats")
        return v


class PatternResponse(BaseModel):
    clusters: Optional[List[int]] = None
    centroids: Optional[List[List[float]]] = None
    anomalies: Optional[List[int]] = None
    method: str


class MonteCarloSpec(BaseModel):
    distribution: Literal["normal", "uniform"]
    params: Dict[str, float]
    iterations: int = 1000


class AgentSpec(BaseModel):
    agents: int = 10
    steps: int = 10


class SimulationRequest(BaseModel):
    type: Literal["monte_carlo", "agents"]
    monte_carlo: Optional[MonteCarloSpec] = None
    agents: Optional[AgentSpec] = None


class SimulationResponse(BaseModel):
    results: Dict[str, float] | Dict[str, List[float]]
    type: str


class BinaryLP(BaseModel):
    c: List[float]
    A: List[List[float]]
    b: List[float]
    weights: Optional[List[float]] = None


class Knapsack(BaseModel):
    values: List[float]
    weights: List[float]
    capacity: float


class OptimizeRequest(BaseModel):
    problem: Literal["binary_lp", "knapsack"]
    binary_lp: Optional[BinaryLP] = None
    knapsack: Optional[Knapsack] = None


class OptimizeResponse(BaseModel):
    objective: float
    selection: List[int]
    method: str


class CyberAnomalyRequest(BaseModel):
    values: List[float]
    z_threshold: float = 3.0


class CyberGraphEdge(BaseModel):
    src: str
    dst: str
    prob: float = 0.5
    impact: float = 1.0


class AttackSimRequest(BaseModel):
    nodes: List[str]
    edges: List[CyberGraphEdge]
    start: str
    target: str
    iterations: int = 1000


class AttackSimResponse(BaseModel):
    success_prob: float
    avg_impact: float
    paths_checked: int
