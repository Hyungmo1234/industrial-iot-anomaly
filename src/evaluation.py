"""모델 평가 지표: 분류 / 회귀 / (비지도) 이상탐지."""

import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    confusion_matrix,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    precision_score,
    r2_score,
    recall_score,
    roc_auc_score,
)


def classification_metrics(y_true, y_pred, y_score=None) -> dict:
    """이진 분류 지표. y_score 는 양성(1) 확률 또는 점수 (ROC-AUC, PR-AUC 계산용)."""
    y_true = np.asarray(y_true).astype(int)
    y_pred = np.asarray(y_pred).astype(int)
    result = {
        "accuracy": accuracy_score(y_true, y_pred),
        "precision": precision_score(y_true, y_pred, zero_division=0),
        "recall": recall_score(y_true, y_pred, zero_division=0),
        "f1": f1_score(y_true, y_pred, zero_division=0),
    }
    if y_score is not None and len(np.unique(y_true)) == 2:
        result["roc_auc"] = roc_auc_score(y_true, y_score)
        result["pr_auc"] = average_precision_score(y_true, y_score)
    return {k: round(float(v), 4) for k, v in result.items()}


def regression_metrics(y_true, y_pred) -> dict:
    """회귀 지표: MAE, RMSE, R²."""
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)
    mse = mean_squared_error(y_true, y_pred)
    return {
        "mae": round(float(mean_absolute_error(y_true, y_pred)), 4),
        "rmse": round(float(np.sqrt(mse)), 4),
        "r2": round(float(r2_score(y_true, y_pred)), 4),
    }


def anomaly_metrics(y_true, anomaly_pred, anomaly_score=None) -> dict:
    """비지도 이상탐지 결과를 정답 라벨과 비교한다.

    anomaly_pred: 1 = 이상, 0 = 정상 (sklearn 의 -1/1 출력이면 to_anomaly_label 로 먼저 변환)
    anomaly_score: 클수록 이상에 가까운 점수 (ROC-AUC, PR-AUC 계산용)
    """
    return classification_metrics(y_true, anomaly_pred, anomaly_score)


def to_anomaly_label(sklearn_pred) -> np.ndarray:
    """IsolationForest, LOF 등의 출력(-1: 이상, 1: 정상)을 1: 이상, 0: 정상으로 바꾼다."""
    return (np.asarray(sklearn_pred) == -1).astype(int)


def threshold_by_ratio(scores, contamination: float = 0.05) -> np.ndarray:
    """이상 점수가 큰 상위 contamination 비율을 이상(1)으로 표시한다."""
    scores = np.asarray(scores, dtype=float)
    cutoff = np.quantile(scores, 1 - contamination)
    return (scores >= cutoff).astype(int)


def confusion_table(y_true, y_pred) -> pd.DataFrame:
    """혼동 행렬을 보기 좋은 표로 돌려준다."""
    cm = confusion_matrix(np.asarray(y_true).astype(int), np.asarray(y_pred).astype(int), labels=[0, 1])
    return pd.DataFrame(cm, index=["실제 정상(0)", "실제 이상(1)"], columns=["예측 정상(0)", "예측 이상(1)"])


class Leaderboard:
    """여러 모델의 결과를 모아 비교표를 만든다.

    사용 예:
        lb = Leaderboard()
        lb.add("RandomForest", classification_metrics(y_test, pred, proba))
        lb.to_frame(sort_by="f1")
    """

    def __init__(self):
        self.rows: list[dict] = []

    def add(self, model_name: str, metrics: dict, **extra) -> None:
        self.rows.append({"model": model_name, **metrics, **extra})

    def to_frame(self, sort_by: str | None = None, ascending: bool = False) -> pd.DataFrame:
        df = pd.DataFrame(self.rows)
        if sort_by and sort_by in df.columns:
            df = df.sort_values(sort_by, ascending=ascending).reset_index(drop=True)
        return df
