# industrial-iot-anomaly

**현대 AI 인사이트 캠퍼스 1차 프로젝트 · 4조**
주제: 설비 운영 데이터를 활용한 이상 탐지 및 예측 모델링

Kaggle **Industrial IoT Dataset (Synthetic)** 을 사용해 설비 이상(고장) 탐지와 잔여 수명(RUL) 예측 모델을 만드는 팀 저장소입니다.
팀원뿐 아니라 누구든 소스를 받아 자유롭게 실험할 수 있도록 공개합니다. 각자 `workspace/<본인이름>/` 폴더에서 마음껏 커밋하면 됩니다.

- 제출 마감: 2026-12-23 12:00 (KST)

## 데이터셋

- 출처: [Industrial IoT Dataset (Synthetic) — Kaggle](https://www.kaggle.com/datasets/canozensoy/industrial-iot-dataset-synthetic/data) (작성자: submodular, 라이선스 Apache 2.0)
- 파일: `factory_sensor_simulator_2040.csv` (약 51 MB, 500,000행 × 22열)
- 내용: 가상의 스마트 공장에 있는 설비 50만 대의 센서값, 운영 지표, 정비 이력. 설비 종류(`Machine_Type`)는 33종(CNC_Mill, Furnace, Robot_Arm, Laser_Cutter 등). **실제 데이터가 아닌 합성(synthetic) 데이터**입니다.
- 한 행 = 설비 한 대 (`Machine_ID`가 모두 고유함). 시간 순서가 있는 시계열 데이터가 아닙니다.

### 컬럼 (실제 파일을 내려받아 확인함)

| 컬럼 | 타입 | 설명 |
|---|---|---|
| `Machine_ID` | 문자 | 설비 ID (`MC_000000` …), 행마다 고유 → 모델 입력에서 제외 |
| `Machine_Type` | 문자 | 설비 종류 (33종) |
| `Installation_Year` | 정수 | 설치 연도 (2000~2040) |
| `Operational_Hours` | 정수 | 누적 가동 시간 |
| `Temperature_C` | 실수 | 온도 (°C) |
| `Vibration_mms` | 실수 | 진동 (mm/s) — 음수 값 11,467건 있음 |
| `Sound_dB` | 실수 | 소음 (dB) |
| `Oil_Level_pct` | 실수 | 오일 잔량 (%) |
| `Coolant_Level_pct` | 실수 | 냉각수 잔량 (%) |
| `Power_Consumption_kW` | 실수 | 소비 전력 (kW) — 음수 값 15,175건 있음 |
| `Last_Maintenance_Days_Ago` | 정수 | 마지막 정비 후 경과일 |
| `Maintenance_History_Count` | 정수 | 누적 정비 횟수 |
| `Failure_History_Count` | 정수 | 누적 고장 횟수 |
| `AI_Supervision` | 불리언 | AI 감독 여부 (True 약 30%) |
| `Error_Codes_Last_30_Days` | 정수 | 최근 30일 오류 코드 수 |
| `AI_Override_Events` | 정수 | AI 개입(오버라이드) 횟수 |
| `Laser_Intensity` | 실수 | 레이저 강도 — `Laser_Cutter`에만 값 있음 (결측 97.0%) |
| `Hydraulic_Pressure_bar` | 실수 | 유압 (bar) — `Hydraulic_Press`, `Injection_Molder`에만 값 있음 (결측 93.9%) |
| `Coolant_Flow_L_min` | 실수 | 냉각수 유량 (L/min) — `CNC_Lathe`, `CNC_Mill`, `Industrial_Chiller`에만 값 있음 (결측 90.9%) |
| `Heat_Index` | 실수 | 열 지수 — `Boiler`, `Furnace`, `Heat_Exchanger`에만 값 있음 (결측 91.0%) |
| **`Remaining_Useful_Life_days`** | 실수 | **타깃 (회귀)**: 잔여 수명(일), 0~1133 |
| **`Failure_Within_7_Days`** | 불리언 | **타깃 (이진 분류)**: 7일 내 고장 여부, True 약 6.0% (불균형) |

> 참고: 위 4개의 설비 종류별 컬럼은 "값이 빠진 것"이 아니라 **해당 설비 종류에만 측정되는 값**이라 다른 종류에서는 비어 있습니다.
> 또 `Failure_Within_7_Days`가 True인 행은 모두 `Remaining_Useful_Life_days` ≤ 7 입니다. 한쪽 타깃을 예측할 때 다른 타깃을 입력 변수로 넣으면 **정답 누수(leakage)** 가 되므로 주의하세요.

## 폴더 구조

```
industrial-iot-anomaly/
├── README.md                 # 이 문서
├── CONTRIBUTING.md           # 협업(깃) 방법
├── LICENSE                   # MIT
├── requirements.txt
├── data/
│   ├── raw/                  # 원본 CSV 위치 (git에 올리지 않음)
│   └── processed/            # 전처리 결과 (git에 올리지 않음)
├── notebooks/
│   └── 00_EDA_template.ipynb # 탐색적 데이터 분석 템플릿
├── src/                      # 공용 함수 모음
│   ├── __init__.py
│   ├── data_loader.py        # 데이터 불러오기, 결측치 요약
│   ├── preprocessing.py      # 결측치 처리, 인코딩, 분할
│   └── evaluation.py         # 분류 / 회귀 / 이상탐지 평가 지표
├── workspace/
│   ├── README.md             # 개인 작업 폴더 사용법
│   └── example/              # 개인 폴더 예시
├── models/                   # 저장한 모델 (git에 올리지 않음)
├── reports/figures/          # 보고서용 그래프 이미지 (git에 올리지 않음)
└── docs/                     # 기획안, 발표자료 등 문서
```

## 빠른 시작

```bash
# 1. 저장소 받기
git clone https://github.com/Hyungmo1234/industrial-iot-anomaly.git
cd industrial-iot-anomaly

# 2. 가상환경 만들기 (Windows는 .venv\Scripts\activate)
python -m venv .venv
source .venv/bin/activate

# 3. 라이브러리 설치
pip install -r requirements.txt
```

### 데이터 받기

`data/raw/` 폴더에 `factory_sensor_simulator_2040.csv` 를 넣어 주세요. (이 파일은 git에 올라가지 않습니다.)

**방법 A — Kaggle CLI**
```bash
pip install kaggle
# Kaggle > Settings > API 에서 받은 kaggle.json 을 ~/.kaggle/kaggle.json 에 두기
kaggle datasets download -d canozensoy/industrial-iot-dataset-synthetic -p data/raw --unzip
```

**방법 B — 직접 다운로드**
1. [데이터셋 페이지](https://www.kaggle.com/datasets/canozensoy/industrial-iot-dataset-synthetic/data)에서 Download (Kaggle 로그인 필요)
2. 압축을 풀고 `factory_sensor_simulator_2040.csv` 를 `data/raw/` 에 넣기

### 실행

```bash
jupyter notebook notebooks/00_EDA_template.ipynb
# 또는 파이썬에서
python -c "from src.data_loader import load_raw; print(load_raw().shape)"
```

## 협업 규칙 (요약)

1. 작업 시작 전에 항상 `git pull` 로 최신 상태를 받습니다.
2. 개인 실험은 `workspace/<본인이름>/` 폴더에서 합니다. 다른 사람 폴더는 건드리지 않습니다.
3. 커밋 메시지는 `[이름] 내용` 형식으로 씁니다. 예: `[형모] EDA 결측치 분석 추가`
4. 데이터(CSV), 모델 파일, 큰 결과물은 커밋하지 않습니다.
5. `src/`, `notebooks/` 같은 공용 파일을 바꿀 때는 브랜치를 만들고 Pull Request로 합치는 것을 권장합니다.

자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md) 를 보세요.

## 라이선스

코드는 [MIT License](LICENSE) 입니다. 데이터셋은 Kaggle 원본의 Apache 2.0 라이선스를 따릅니다.
