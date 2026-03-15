from typing import List


def moving_average(series: List[float], window: int) -> List[float]:
    if window <= 0:
        return []
    res = []
    for i in range(len(series)):
        start = max(0, i - window + 1)
        s = series[start : i + 1]
        res.append(sum(s) / len(s))
    return res


class PredictionEngine:
    def load_data(self, source):
        return source

    def preprocess(self, data):
        return data

    def train(self, data):
        return {}

    def save_model(self, path: str):
        return True

    def predict(self, engine: str, time_series: List[float], horizon: int, window: int) -> List[float]:
        if engine == "moving_average":
            hist = time_series[:]
            for _ in range(horizon):
                ma = moving_average(hist, window)
                hist.append(ma[-1] if ma else 0.0)
            return hist[-horizon:]
        if engine == "naive":
            last = time_series[-1] if time_series else 0.0
            return [last for _ in range(horizon)]
        last = time_series[-1] if time_series else 0.0
        return [last for _ in range(horizon)]

