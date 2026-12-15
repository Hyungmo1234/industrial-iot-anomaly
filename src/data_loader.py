"""데이터 불러오기와 기본 요약 함수.

사용 예:
    from src.data_loader import load_raw, missing_summary
    df = load_raw()
    print(missing_summary(df))
"""

from pathlib import Path

import pandas as pd

RAW_FILENAME = "factory_sensor_simulator_2040.csv"

# 타깃 컬럼 (Kaggle 설명 및 실제 파일로 확인)
REGRESSION_TARGET = "Remaining_Useful_Life_days"      # 잔여 수명(일)
CLASSIFICATION_TARGET = "Failure_Within_7_Days"       # 7일 내 고장 여부
TARGET_COLUMNS = [REGRESSION_TARGET, CLASSIFICATION_TARGET]

# 모델 입력으로 쓰지 않는 식별자
ID_COLUMNS = ["Machine_ID"]

# 특정 설비 종류에만 값이 있는 컬럼 (나머지는 비어 있음)
MACHINE_SPECIFIC_COLUMNS = [
    "Laser_Intensity",          # Laser_Cutter
    "Hydraulic_Pressure_bar",   # Hydraulic_Press, Injection_Molder
    "Coolant_Flow_L_min",       # CNC_Lathe, CNC_Mill, Industrial_Chiller
    "Heat_Index",               # Boiler, Furnace, Heat_Exchanger
]


def find_project_root(start=None) -> Path:
    """현재 위치에서 위로 올라가며 저장소 루트(requirements.txt 와 src/ 가 있는 곳)를 찾는다."""
    here = Path(start) if start is not None else Path.cwd()
    here = here.resolve()
    for candidate in [here, *here.parents]:
        if (candidate / "requirements.txt").exists() and (candidate / "src").is_dir():
            return candidate
    return here


def raw_data_path(filename: str = RAW_FILENAME) -> Path:
    """data/raw/<파일명> 경로를 돌려준다."""
    return find_project_root() / "data" / "raw" / filename


def load_raw(path=None, nrows: int | None = None) -> pd.DataFrame:
    """원본 CSV를 읽어 DataFrame으로 돌려준다.

    path 를 주지 않으면 data/raw/factory_sensor_simulator_2040.csv 를 읽는다.
    nrows 를 주면 앞의 일부 행만 읽는다 (빠른 테스트용).
    """
    csv_path = Path(path) if path is not None else raw_data_path()
    if not csv_path.exists():
        raise FileNotFoundError(
            f"데이터 파일을 찾을 수 없습니다: {csv_path}\n"
            "README의 '데이터 받기' 안내대로 Kaggle에서 내려받아 data/raw/ 에 넣어 주세요."
        )
    return pd.read_csv(csv_path, nrows=nrows)


def missing_summary(df: pd.DataFrame) -> pd.DataFrame:
    """컬럼별 자료형, 결측 개수, 결측 비율(%), 고유값 개수를 표로 돌려준다."""
    out = pd.DataFrame(
        {
            "dtype": df.dtypes.astype(str),
            "missing": df.isna().sum(),
            "missing_pct": (df.isna().mean() * 100).round(2),
            "nunique": df.nunique(dropna=True),
        }
    )
    return out.sort_values("missing", ascending=False)


def split_features_targets(df: pd.DataFrame):
    """입력 변수 X 와 두 타깃 (y_reg, y_clf) 을 분리한다.

    한쪽 타깃을 예측할 때 다른 타깃이 입력에 들어가지 않도록 두 타깃과 ID를 모두 뺀다.
    """
    drop_cols = [c for c in TARGET_COLUMNS + ID_COLUMNS if c in df.columns]
    X = df.drop(columns=drop_cols)
    y_reg = df[REGRESSION_TARGET] if REGRESSION_TARGET in df.columns else None
    y_clf = df[CLASSIFICATION_TARGET] if CLASSIFICATION_TARGET in df.columns else None
    if y_clf is not None and y_clf.dtype == bool:
        y_clf = y_clf.astype(int)
    return X, y_reg, y_clf
