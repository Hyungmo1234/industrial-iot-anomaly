# 협업 가이드 (처음 깃을 쓰는 분들을 위해)

이 저장소는 여러 사람이 함께 쓰는 곳입니다. 아래 순서만 지키면 서로의 작업을 덮어쓰지 않고 마음껏 커밋할 수 있습니다.

## 1. 처음 한 번만: 저장소 받기

```bash
git clone https://github.com/Hyungmo1234/industrial-iot-anomaly.git
cd industrial-iot-anomaly
```

> push(올리기)를 하려면 저장소에 쓰기 권한이 있어야 합니다. 권한이 없다면 팀장에게 요청하거나, 본인 계정으로 Fork 한 뒤 Pull Request를 보내면 됩니다.

## 2. 작업을 시작할 때마다: 최신 내용 받기

```bash
git pull origin main
```

## 3. 내 작업 공간 정하기

- **기본: 개인 폴더** `workspace/<본인이름>/`
  ```bash
  mkdir -p workspace/hong   # 예: 본인 이름(영문)
  ```
  이 폴더 안에서는 무엇이든 자유롭게 만들고 커밋해도 됩니다. 다른 사람과 겹칠 일이 거의 없습니다.
- **공용 파일(`src/`, `notebooks/`, `README.md` 등)을 바꿀 때: 브랜치**
  ```bash
  git switch -c hong/feature-preprocessing
  ```

## 4. 변경 내용 확인하고 커밋하기

```bash
git status                 # 바뀐 파일 확인 (데이터 파일이 끼어 있지 않은지 꼭 확인!)
git add workspace/hong     # 올릴 파일만 골라서 추가
git commit -m "[hong] 결측치 처리 실험 추가"
```

### 커밋 메시지 규칙

`[이름] 내용` 형식

- `[hong] EDA 그래프 추가`
- `[kim] RandomForest 분류 모델 학습`
- `[형모] README 데이터 설명 수정`

## 5. 올리기 (push)

```bash
git push origin main                 # 개인 폴더 작업
# 또는 브랜치에서 작업했다면
git push -u origin hong/feature-preprocessing
```

push가 거절되면(`rejected`) 다른 사람이 먼저 올린 것입니다. 아래처럼 받아서 합친 뒤 다시 올립니다.

```bash
git pull --rebase origin main
git push origin main
```

## 6. Pull Request (선택)

브랜치에서 공용 파일을 바꿨다면 GitHub에서 **Compare & pull request** 를 눌러 PR을 만들고, 팀원이 확인한 뒤 `main`에 합칩니다.
개인 폴더 작업은 PR 없이 `main`에 바로 올려도 됩니다.

## 충돌(conflict)을 피하는 방법

- 각자 **자기 폴더**에서만 작업합니다. 다른 사람 폴더의 파일은 수정하지 않습니다.
- **데이터 파일(CSV, ZIP)과 큰 결과물(모델 `.pkl`, 큰 이미지)은 커밋하지 않습니다.** 이미 `.gitignore`에 설정되어 있지만, `git add .` 전에 `git status`로 한 번 확인하세요.
- 노트북은 커밋 전에 출력(output)을 지워 두면 용량이 줄고 충돌이 줄어듭니다. (선택)
  ```bash
  jupyter nbconvert --clear-output --inplace notebooks/내노트북.ipynb
  ```
- 작업 시작 전과 push 전에 `git pull` 하는 습관을 들입니다.
- 충돌이 났다면 당황하지 말고 파일 안의 `<<<<<<<`, `=======`, `>>>>>>>` 표시 부분을 정리한 뒤 다시 `git add` → `git commit` 하면 됩니다. 모르겠으면 팀원에게 물어보세요.

## 코드 스타일

- 함수는 `src/` 에 모아 여러 사람이 같이 쓸 수 있게 합니다.
- 노트북 파일 이름은 `번호_이름_내용.ipynb` 처럼 알아보기 쉽게 짓습니다. 예: `01_hong_baseline_rf.ipynb`
