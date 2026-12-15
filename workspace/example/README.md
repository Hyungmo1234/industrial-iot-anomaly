# 개인 폴더 예시

이 폴더처럼 `workspace/<본인이름>/` 을 만들고 그 안에 작업 파일을 두면 됩니다.

예시 구성:

```
workspace/example/
├── README.md        # 내가 무엇을 하고 있는지 메모
└── (노트북, 스크립트, 메모 등 자유롭게)
```

노트북에서 공용 함수를 쓰려면 저장소 루트를 경로에 추가하세요.

```python
import sys
sys.path.append("../..")   # workspace/이름/ 에서 실행할 때
from src.data_loader import load_raw
df = load_raw()
```
