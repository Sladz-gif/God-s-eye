# Universal Intelligence Engine Backend

## Overview
- FastAPI backend implementing modular engines: pattern discovery, prediction, knowledge graph, simulation, optimization, and a cybersecurity vertical.
- Ready for dataset integration and model training in Colab via clear load/preprocess/train/save hooks.

## Quick Start
1. Python 3.10+
2. Install deps:
   ```bash
   pip install -r requirements.txt
   ```
3. Run:
   ```bash
   uvicorn app.main:app --reload
   ```

## Endpoints
- POST /predict
  - Body: `{ "engine": "naive"|"moving_average", "time_series": [..], "horizon": N, "window": W }`
  - Returns predictions.
- POST /discover_patterns
  - Body: `{ "method": "kmeans"|"zscore", "data": [[..]], "k": K, "z_threshold": Z }`
  - Returns clusters/centroids or anomaly indexes.
- POST /simulate
  - Body: Monte Carlo `{ "type": "monte_carlo", "monte_carlo": { "distribution": "normal"|"uniform", "params": {...}, "iterations": 1000 }}` or Agents `{ "type": "agents", "agents": { "agents": A, "steps": S }}`
  - Returns summary stats.
- POST /optimize
  - Body: Binary LP `{ "problem": "binary_lp", "binary_lp": { "c": [], "A": [[]], "b": [], "weights": [] }}` or Knapsack `{ "problem": "knapsack", "knapsack": { "values": [], "weights": [], "capacity": C }}`
  - Returns objective and selected indices.
- POST /cyber/anomalies
  - Body: `{ "values": [], "z_threshold": Z }`
  - Returns anomaly indexes.
- POST /cyber/attack_sim
  - Body: `{ "nodes": [], "edges": [{ "src": "", "dst": "", "prob": p, "impact": i }], "start": "", "target": "", "iterations": 1000 }`
  - Returns success probability and average impact.

## Engines and Training Hooks
- Each engine exposes `load_data`, `preprocess`, `train`, and `save_model` methods.
- Keep datasets external; wire in Colab to train and persist models later.

## Notes
- Algorithms are lightweight and CPU-only to avoid heavy deps; swap in `numpy`, `scikit-learn`, `networkx`, or OR tools as needed.
- Frontend is out of scope for this stage.
