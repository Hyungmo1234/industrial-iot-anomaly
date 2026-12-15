"""전처리 도우미 함수: 결측치 처리, 범주형 인코딩, 학습/평가 분할."""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.data_loader import MACHINE_SPECIFIC_COLUMNS


def fill_missing(df: pd.DataFrame, strategy: str = "median", columns=None, fill_value=None) -> pd.DataFrame:
    """수치형 컬럼의 결측치를 채운다.

    strategy: "median" | "mean" | "zero" | "constant" (fill_value 사용) | "drop" (결측 행 삭제)
    columns: 대상 컬럼 목록. None 이면 결측이 있는 모든 수치형 컬럼.
    """
    out = df.copy()
    if columns is None:
        columns = [c for c in out.columns if out[c].isna().any() and pd.api.types.is_numeric_dtype(out[c])]
    if strategy == "drop":
        return out.dropna(subset=columns)
    for col in columns:
        if strategy == "median":
            value = out[col].median()
        elif strategy == "mean":
            value = out[col].mean()
        elif strategy == "zero":
            value = 0
        elif strategy == "constant":
            if fill_value is None:
                raise ValueError("strategy='constant' 이면 fill_value 를 지정해야 합니다.")
            value = fill_value
        else:
            raise ValueError(f"알 수 없는 strategy: {strategy}")
        out[col] = out[col].fillna(value)
    return out


def add_missing_indicators(df: pd.DataFrame, columns=None) -> pd.DataFrame:
    """결측 여부를 0/1 컬럼(<컬럼명>_missing)으로 추가한다.

    설비 종류별 컬럼은 결측 자체가 '해당 설비가 아님'이라는 정보이므로 표시해 두면 도움이 된다.
    """
    out = df.copy()
    if columns is None:
        columns = [c for c in MACHINE_SPECIFIC_COLUMNS if c in out.columns]
    for col in columns:
        out[f"{col}_missing"] = out[col].isna().astype(int)
    return out


def encode_categoricals(df: pd.DataFrame, columns=None) -> pd.DataFrame:
    """범주형(문자) 컬럼을 원-핫 인코딩한다. columns 가 None 이면 문자형 컬럼 전부."""
    if columns is None:
        columns = [
            c for c in df.columns
            if df[c].dtype == object or str(df[c].dtype) in ("str", "string", "category")
        ]
    return pd.get_dummies(df, columns=columns, dtype=int)


def bool_to_int(df: pd.DataFrame) -> pd.DataFrame:
    """불리언 컬럼을 0/1 정수로 바꾼다."""
    out = df.copy()
    for col in out.columns:
        if out[col].dtype == bool:
            out[col] = out[col].astype(int)
    return out


def make_onehot_encoder() -> OneHotEncoder:
    """처음 보는 범주가 나와도 오류가 나지 않는 OneHotEncoder."""
    return OneHotEncoder(handle_unknown="ignore", sparse_output=False)


def scale_numeric(train: pd.DataFrame, test: pd.DataFrame, columns):
    """학습 데이터로 StandardScaler 를 맞추고 학습/평가 데이터에 적용한다 (누수 방지).

    반환: (변환된 train, 변환된 test, scaler)
    """
    scaler = StandardScaler()
    train_out, test_out = train.copy(), test.copy()
    train_out[columns] = scaler.fit_transform(train[columns])
    test_out[columns] = scaler.transform(test[columns])
    return train_out, test_out, scaler


def split_train_test(X, y, test_size: float = 0.2, random_state: int = 42, stratify=None):
    """학습/평가 데이터 분할. 분류 문제라면 stratify=y 를 주면 클래스 비율이 유지된다."""
    return train_test_split(X, y, test_size=test_size, random_state=random_state, stratify=stratify)


def clip_negative(df: pd.DataFrame, columns, lower: float = 0.0) -> pd.DataFrame:
    """물리적으로 음수가 될 수 없는 값(진동, 전력 등)의 음수를 lower 로 자른다."""
    out = df.copy()
    for col in columns:
        if col in out.columns:
            out[col] = out[col].clip(lower=lower)
    return out
