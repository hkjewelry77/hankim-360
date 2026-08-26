# hankim-360

한김주얼리 360° 제품 뷰어. **이 저장소는 GitHub Pages 로 서빙되는 라이브 웹서버입니다.**

## ⚠️ 삭제 금지

카페24 상품 상세페이지가 아래 주소를 iframe 으로 임베드합니다. 저장소를 지우거나 비공개로 바꾸면 **판매 중인 상품 페이지의 360 뷰어가 즉시 404** 가 됩니다.

```
https://hkjewelry77.github.io/hankim-360/r/{코드}/
```

| 코드 | 제품 |
|---|---|
| `ring-01` ~ `ring-04` | 반지 4종 |
| `brac-01` ~ `brac-04` | 팔찌 4종 |

임베드 코드는 `embed_snippets.html` 에서 복사해 씁니다.

```html
<iframe src="https://hkjewelry77.github.io/hankim-360/r/ring-01/"
        width="100%" height="520" loading="lazy"
        style="border:0;max-width:640px;aspect-ratio:1/1"
        title="HK Jewelry 360"></iframe>
```

## 구성

| 경로 | 내용 |
|---|---|
| `r/{코드}/` | Orbitvu 뷰어 번들 — 프레임 jpg + js/css/html/xml |
| `assets/` | 공통 자산 |
| `index.html` | 목록 페이지 |
| `embed_snippets.html` | 상품페이지 삽입 코드 |
| `_build_360.py` · `_finalize_360.py` | 프레임 전처리·빌드 스크립트 |
| `.nojekyll` | Pages 가 `_` 시작 폴더를 무시하지 않게 함 — **지우지 말 것** |

## 프레임 전처리 표준 (포토샵)

기둥 x중심 실측 → 오프셋 산출 → `execute_script` 배치(translate + 흰배경 + 1024) → **오차 ≤1px 검산**.
정렬이 틀어지면 회전 시 제품이 흔들려 보입니다.

## 운영 규칙

- **공개(public) 유지** — Pages 무료 티어는 공개 저장소에서만 동작합니다.
- 배포 = `main` 브랜치 push. Pages 빌드는 1~3분.
- 변경 후 반드시 **프레시 로드로 실물 확인** (캐시본 검증 금지).
- 이미지가 무거우므로 이 저장소만 예외적으로 프레임을 추적합니다. 다른 저장소는 이미지 금지 (정본 = `E:\HK-Media`).

## 이력

2026-08-26 저장소 재구성 중 Pages 의존성을 모르고 삭제 → 뷰어 8개 404. 즉시 재생성·복원하여 8/8 200 확인.
**교훈: 저장소를 지우기 전 "이것이 무엇을 서빙하는가"를 먼저 확인한다** (LESSONS §L-4).
