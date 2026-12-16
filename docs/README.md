# 문서 목록

이 폴더의 문서는 리뷰 논문(`../paper/`)을 자세히 풀어 쓴 것이다. 리뷰 논문이 3쪽에 넣지 못한 표, 코드, 절차를 문서마다 물음 하나씩으로 나눠 다룬다. 사실은 메타 블로그, 기술 보고서, 메타 저장소 셋의 문서, 이 저장소의 실행 결과에서 가져왔고, 문서마다 끝의 「출처」에 그 위치를 적었다. 용어는 [glossary.md](glossary.md) 에 모았다.

## 문서

표. 문서와 다루는 내용

| 문서 | 다루는 내용 | 그림·표 |
|---|---|---|
| [01-overview.md](01-overview.md) | 메타가 공개한 자료와 이 저장소가 다루는 범위 | 그림 1-1, 표 1-1·1-2 |
| [02-lhl-language.md](02-lhl-language.md) | LHL 언어의 구성과, 「명세를 만족한다」를 나타내는 Lean 명제 `Holds` | 그림 2-1, 표 2-1~2-3 |
| [03-proof-methods.md](03-proof-methods.md) | 같은 명제를 증명하는 네 방법과 방법마다 에이전트가 제공하는 것 | 그림 3-1, 표 3-1·3-2 |
| [04-grading-and-trust.md](04-grading-and-trust.md) | 에이전트가 낸 증명의 채점 절차와 신뢰하는 구성 요소 | 그림 4-1, 표 4-1~4-3 |
| [05-experiments.md](05-experiments.md) | 세 벤치마크에서 네 방법의 성공률과 그 차이 | 그림 5-1, 표 5-1~5-4 |
| [06-code-proof-skill.md](06-code-proof-skill.md) | 스킬의 구조와 세 갈래를 고르는 기준 | 그림 6-1, 표 6-1·6-2 |
| [07-breeze.md](07-breeze.md) | Breeze 가 함수를 증명·반박하는 절차와 판정의 뜻 | 그림 7-1, 표 7-1~7-3 |
| [08-flight-and-cert.md](08-flight-and-cert.md) | Flight·Cert 와 Breeze 의 차이 | 표 8-1 |
| [09-example-transfer.md](09-example-transfer.md) | 이 저장소에서 스킬을 실행한 결과 | 그림 9-1, 표 9-1~9-3 |
| [10-spec-gap.md](10-spec-gap.md) | 증명까지 통과한 명세에서 빠진 것과 그것을 찾은 과정 | 그림 10-1, 표 10-1 |
| [11-related-work.md](11-related-work.md) | LHL 과 code-proof 가 놓인 연구 흐름 | — |
| [12-windows.md](12-windows.md) | 이 예시를 윈도우 PC 에서 다시 실행하는 방법 | 표 12-1·12-2 |
| [13-demo.md](13-demo.md) | 예시를 단계별로 다시 검사하는 시연과 검사 스크립트가 받지 않는 증명 | 그림 13-1, 표 13-1~13-3 |
| [glossary.md](glossary.md) | 이 저장소가 쓰는 용어와 영어 원어, 출처 | 용어 표 |

## 읽는 순서

- LHL 만 볼 때: [02](02-lhl-language.md) → [03](03-proof-methods.md) → [04](04-grading-and-trust.md) → [05](05-experiments.md)
- 스킬 예시만 볼 때: [06](06-code-proof-skill.md) → [07](07-breeze.md) → [09](09-example-transfer.md) → [10](10-spec-gap.md)
- 전체를 빨리 볼 때: [01](01-overview.md) → [06](06-code-proof-skill.md) → [09](09-example-transfer.md)
- 시연할 때: [09](09-example-transfer.md) → [13](13-demo.md)
