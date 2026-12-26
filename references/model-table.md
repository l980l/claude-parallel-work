# 모델 기준표

- 기준일: 2026-12-26
- 비교한 모델: Haiku 5.5, Sonnet 5.6, Opus 5.6, Fable 5.2
- 갱신 방법: [update-models.md](update-models.md)

## 작업별 기준

| 유형 | 모델 | effort | 이유 |
|---|---|---|---|
| 찾기, 목록 만들기, 단순 조사 | Haiku | medium | 단가가 가장 낮다. low는 긴 작업에서 검색이나 확인을 건너뛰기 쉽다고 공식 문서가 밝힌다. |
| 방법이 정해진 수정: 이름 변경, 문구, 형식, 간격·색 조정 | Sonnet | low | 판단할 것이 적다. |
| 명세가 분명한 작은 구현, 테스트 작성, 문서 | Sonnet | medium | low보다 조금 더 들고 점수가 오른다. |
| 일반 기능 구현, 비교와 추천이 필요한 조사 | Opus | medium | Sonnet/high와 비용이 비슷하고 점수는 더 높다. |
| UI 설계와 구현, 여러 곳에 걸친 구현, 원인을 모르는 버그, 코드 리뷰 | Opus | high | medium보다 약 1.3배 들고 종합 점수가 오른다. |
| 구조 설계, 보안, 데이터 이전처럼 틀리면 되돌리기 어려운 일 | Opus | xhigh | 비용이 급히 뛰기 직전 단계다. |
| Opus/xhigh로도 실패한 일 | Opus | max | 점수가 가장 높지만 xhigh의 약 3.4배가 든다. |
| Opus/max로도 실패한 일, 몇 시간씩 이어지는 추론 작업 | Fable | high | 공식 문서가 권하는 다음 단계다. 아래 측정에서는 Opus보다 비싸고 점수가 낮으므로 기본으로 쓰지 않는다. |

**쓰지 않는 조합:** Sonnet/high 이상. Opus/low가 비슷하거나 더 싼 값에 점수가 더 높다.

## 사용자가 고정한 기준

갱신해도 바꾸지 않는다. 위 표와 다르면 이쪽을 따른다.

(없음)

## 근거

같은 표 안에서만 비교한다. 비용은 API 정가 기준 추정치라 구독 사용량과 다를 수 있다.

### 종합 지능: Artificial Analysis Intelligence Index v5.1

점수 / 작업당 비용. [Digital Applied가 2026-12-21에 옮긴 값](https://www.digitalapplied.com/blog/claude-opus-5-6-sonnet-5-6-pricing-benchmarks). Haiku는 [Artificial Analysis 순위표](https://artificialanalysis.ai/leaderboards/models) 값.

| 모델 | low | medium | high | xhigh | max |
|---|---|---|---|---|---|
| Opus 5.6 | 58.7 / $1.42 | 58.9 / $1.58 | 61.2 / $2.12 | 62.0 / $3.35 | 64.8 / $11.37 |
| Sonnet 5.6 | 45.9 / $0.55 | 49.1 / $0.73 | 54.2 / $1.40 | 57.4 / $2.80 | 59.1 / $7.82 |
| Fable 5.2 | - | - | - | - | 61.6 / $32.63 |
| Haiku 5.5 | - | - | - | - | 34 / $2.28 |

### 코딩: FrontierCode 2.0

점수 / 작업당 비용. 점수는 Cognition, 비용은 Anthropic 계산. [AlphaCorp 정리](https://alphacorp.ai/blog/claude-opus-5-6-and-sonnet-5-6-launch-benchmarks-pricing-and-everything-you-need-to-know).

| 모델 | low | medium | high | xhigh | max |
|---|---|---|---|---|---|
| Opus 5.6 | 56.2% / $1.28 | 56.0% / $1.35 | - | 57.6% / $3.12 | 56.0% / - |
| Sonnet 5.6 | 42.1% / $0.48 | 46.6% / $0.59 | - | 52.1% / $1.61 | - |
| Fable 5.2 | - | - | - | 50.2% / $14.19 | - |

### 업무 자동화: Zapier AutomationBench

다섯 번 모두 성공한 비율 / 작업당 비용. [Zapier 보고서](https://zapier.com/benchmarks/claude-opus5_6-report).

| 모델 | low | medium | high | xhigh | max |
|---|---|---|---|---|---|
| Opus 5.6 | 53% / $0.88 | 55% / $0.91 | 59% / $0.97 | 56% / $1.12 | 63% / $1.95 |
| Fable 5.2 | 23% / $1.76 | 28% / $1.83 | 32% / $2.24 | 38% / $2.88 | 45% / $5.27 |

### UI와 웹 화면: Arena WebDev

사람들의 비교 투표, 2026-12-23. [Opus 5.6](https://arena.ai/leaderboard/code/webdev/models/claude-opus-5.6-high-qen5), [Fable 5.2](https://arena.ai/leaderboard/code/webdev/models/claude-fable-5.2-xhigh-dum1).

| 모델 / effort | 전체 | 프론트엔드 | 참고 디자인 재현 | 브랜드·마케팅 | 작업당 비용(중앙값) |
|---|---|---|---|---|---|
| Opus 5.6 / high | 1,853 | 1,900 | 1,871 | 1,778 | $3.72 |
| Fable 5.2 / xhigh | 1,815 | 1,856 | 1,830 | 1,797 | $12.34 |

### 공식 문서

- [가격과 모델 비교](https://platform.claude.com/docs/en/models/overview): 100만 토큰당 입력/출력. Haiku $0.10/$0.50부터, Sonnet $2/$10, Opus $4/$20, Fable $8/$40.
- [effort 권장값](https://platform.claude.com/docs/en/build-with-claude/effort): Haiku, Sonnet, Opus는 medium, Fable은 high에서 시작.

## 근거가 부족한 부분

- Haiku 5.5의 effort별 점수를 찾지 못해 공식 권장값을 따랐다.
- UI 비교는 두 모델의 effort가 다르고, Opus 5.6은 투표가 1,374표로 적다.
- 리뷰, 보안, 구조 설계만 따로 잰 자료는 찾지 않았다. 종합 점수와 틀렸을 때의 피해로 정했다.
