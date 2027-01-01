# Engineering & research evidence / 개발·연구 근거

This guide is a navigation aid for reviewing individual contributions, architecture, test scope, and research limitations. It does not assign a new benchmark score or imply that every project was retrained. / 구현, 기여, 검증 범위와 연구 한계를 탐색하는 안내서입니다. 새로운 성능 수치나 전체 모델 재학습을 의미하지 않습니다.

## Evidence map / 검증 자료 찾기

| Project | Review starting point | What the evidence supports / 근거의 범위 |
|---|---|---|
| [AI CASE FILE](https://github.com/jun5007/AI-CASE-FILE) | [Architecture](https://github.com/jun5007/AI-CASE-FILE/blob/main/LLMfinal/docs/ARCHITECTURE.md), [model card](https://github.com/jun5007/AI-CASE-FILE/blob/main/LLMfinal/models/MODEL_CARD.md) | Retrieval and CPU demo evidence; full GPU rerun remains unverified / 전체 GPU 재검증 필요 |
| [Asthma forecast](https://github.com/jun5007/asthma-medication-forecast) | [Methodology](https://github.com/jun5007/asthma-medication-forecast/blob/main/docs/final_methodology_flow.md), [holdout](https://github.com/jun5007/asthma-medication-forecast/blob/main/docs/final_test_2025_results.md) | Temporal features and historical evaluation / 시간순 검증 |
| [Medical Insight AI](https://github.com/jun5007/medical-insight-ai) | [Validator](https://github.com/jun5007/medical-insight-ai/blob/main/medical_insight_service/validation.py), [tests](https://github.com/jun5007/medical-insight-ai/tree/main/tests) | Synthetic tool results and structured claims, not clinical or live model accuracy / 합성 자료, 구조화 검증 |
| [Medication Bag Safety Check](https://github.com/jun5007/yakbongtu-check) | [Data management](https://github.com/jun5007/yakbongtu-check/blob/main/docs/03_data/DATA_MANAGEMENT.md), [experiments EXP-006–009](https://github.com/jun5007/yakbongtu-check/blob/main/docs/04_experiments/EXPERIMENT_TRACKING.md), [contributions](https://github.com/jun5007/yakbongtu-check/blob/main/docs/CONTRIBUTION_LOG.md) | Catalog inclusion, synthetic retrieval and source-table parity; rule availability, clinical accuracy and real-user utility are not equivalent / 이름 목록 포함률·합성 검색 평가·원본 대조와 실제 복약 안전성을 구분 |
| [Graduation chatbot](https://github.com/jun5007/graduation-requirements-chatbot) | [Rules](https://github.com/jun5007/graduation-requirements-chatbot/blob/main/gradbot/rules.py), [tests](https://github.com/jun5007/graduation-requirements-chatbot/tree/main/tests) | Rule calculation and retrieval on fictional rules / 가상 규정 |
| [BARAM](https://github.com/jun5007/dacon-2026-baram-wind-forecast) | Public notebook and historical comparison in README | Competition rank vs post-competition validation / 순위와 재구성 검증 구분 |
| [Industry returns](https://github.com/jun5007/exchange-rate-synchronization) | [Contributions](https://github.com/jun5007/exchange-rate-synchronization/blob/main/docs/CONTRIBUTIONS.md), [reproducibility](https://github.com/jun5007/exchange-rate-synchronization/blob/main/docs/REPRODUCIBILITY.md) | R research code and contribution; input data not distributed / 원본 비공개 |
| [SpendWise AI](https://github.com/jun5007/spendwise-ai) | [Tests](https://github.com/jun5007/spendwise-ai/tree/main/tests), [decision design](https://github.com/jun5007/spendwise-ai/blob/main/docs/DECISION_LAB_DESIGN.md) | Team integration, synthetic transactions and browser checks / 팀 통합·가상 거래 |
| [TOUCHLINE 26](https://github.com/jun5007/touchline-26-tactics) | [English README](https://github.com/jun5007/touchline-26-tactics/blob/main/README.en.md), [decision logic](https://github.com/jun5007/touchline-26-tactics/tree/main/src/lib/decision) | Decision scoring is a rule-based fit, not a win probability / 승률 아님 |
| [Music Scout](https://github.com/jun5007/ai-music-scout) | [Architecture](https://github.com/jun5007/ai-music-scout/blob/main/docs/ARCHITECTURE.md), [experiments](https://github.com/jun5007/ai-music-scout/blob/main/docs/EXPERIMENT_RESULTS.md), [reproducibility](https://github.com/jun5007/ai-music-scout/blob/main/docs/REPRODUCIBILITY.md) | Historical catalog of 414,737 tracks; 5,000-track pilot, three GPU scenarios/18 recommendations, 161 original tests; public 60-track synthetic demo only / 원본 실험 기록과 공개 데모 구분 |
| [Package dependency network](https://github.com/jun5007/genai-package-dependency-network) | [Public results test](https://github.com/jun5007/genai-package-dependency-network/blob/main/tests/test_published_metrics.py) | Recomputed public graph metrics, not original collection / 공개 결과 재산출 |
| [YouTube topic analysis](https://github.com/jun5007/semiconductor-youtube-topic-analysis) | README and public aggregate outputs | Aggregate analysis, no original comments / 집계 결과 |
| [News/stock EDA](https://github.com/jun5007/issue-stock-eda) | [Association check](https://github.com/jun5007/issue-stock-eda/blob/main/scripts/check_association.py) | Controlled association, not causal inference / 인과관계 아님 |
| [DACON reader analysis](https://github.com/jun5007/dacon-2025-news-reader-analysis) | [Article-level analysis](https://github.com/jun5007/dacon-2025-news-reader-analysis/blob/main/scripts/article_level_summary.py) | Article-month integrity and cohort design / 기사-월 단위 검증 |
| [DACON port matching](https://github.com/jun5007/dacon-2026-port-ai-matching) | [Decision log](https://github.com/jun5007/dacon-2026-port-ai-matching/blob/main/docs/DECISION_LOG_KO.md), [model card](https://github.com/jun5007/dacon-2026-port-ai-matching/blob/main/docs/MODEL_CARD_KO.md) | Policy and artifact integrity, not full model replay / 전체 재실행 아님 |
| [ETRI Human Understanding](https://github.com/jun5007/dacon-etri-human-understanding-2026) | [Experiment summary](https://github.com/jun5007/dacon-etri-human-understanding-2026/blob/main/reports/experiment_summary.md), public refactor and calibration safety tests | 12 sensor logs, seven targets; historical Public 1st / Final Private 118th/409, 195 submissions. Public-score selection and attempted label inference limit interpretation; no achievement claim or score reproduction / 검증 회고·순위의 한계 |
| [Multimodal bias](https://github.com/jun5007/dacon-2026-multimodal-ai-bias) | README and code archive | Research retrospective; experiments do not imply compliant ranked achievement / 회고 |
| [SCPC](https://github.com/jun5007/dacon-2026-samsung-scpc-ai) | README and archived development code | Historical code; static checks not model accuracy / 정적 검사 |
| [Deepvoice](https://github.com/jun5007/dacon-2026-deepvoice-detection) | [Source availability](https://github.com/jun5007/dacon-2026-deepvoice-detection/blob/main/docs/source-availability.md) | Record only; no available source or reproducible model claim / 기록만 공개 |

## System structure / 주요 흐름

### Medical Insight AI: read-only tool calling

```mermaid
flowchart LR
  Q[Question / 질문] --> L[LLM requests a tool]
  L --> D[Allowlisted dispatcher]
  D --> T[Synthetic data analysis]
  T --> L
  L --> V[Structured claim validator]
  V -->|valid| A[Answer with limitations]
  V -->|invalid| E[Safe error]
```

The validator does not establish the truth of unstructured natural language. / 구조화 검증은 자유서술의 실제 정확도를 보증하지 않습니다.

### Graduation requirements: deterministic calculation and document retrieval

```mermaid
flowchart LR
  U[Course record / 이수내역] --> N[Input validation and normalization]
  N --> R[Rules and credit calculation]
  Q[Question / 질의] --> S[Document retrieval]
  R --> A[Status and evidence]
  S --> A
```

Missing rules or contradictory inputs require confirmation; no LLM is used. / 규정 누락 시 확인하며 LLM을 사용하지 않습니다.

### Time-series forecasting

```mermaid
flowchart LR
  D[Monthly observations] --> K[Calendar and key checks]
  K --> F[Past-only lag features]
  F --> T[Earlier training period]
  T --> V[Later validation and holdout]
  V --> M[Metrics and baselines]
```

Temporal splits and baseline comparison do not replace a new independent holdout. / 시간순 분할과 기준선 비교는 새로운 독립 평가를 대체하지 않습니다.

## Technical discussion topics / 기술 면접·연구 토론 준비

These are prompts to explain the implementation using the actual linked source, not scripted claims about personal skills. / 실제 코드와 근거를 보면서 직접 설명하기 위한 질문입니다.

- Why were random splits avoided in forecasting, and which features are available at prediction time? / 왜 랜덤 분할을 피하고 어떤 변수가 예측 시점에 사용 가능한가?
- How can a retrieval score improve while the generated answer remains incorrect? / 검색 점수와 생성 정답률이 왜 다른가?
- Why does structured claim verification not establish free-text truth? / 구조화 claim 검증의 한계는 무엇인가?
- How do duplicate joins inflate an analysis? Which key and cardinality checks prevent it? / 중복 결합이 결과를 부풀리는 이유와 방지 방법은?
- Which components did I design or integrate personally in team work, and how can their impact be verified? / 팀에서 담당한 모듈과 통합 결과를 어떻게 증명할 수 있는가?
- Which comparisons are historical, which are synthetic tests, and which still need independent reruns? / 과거 실험, 합성 테스트, 추가 재검증의 차이는?

## Maintenance / 운영 원칙

Use a pinned dependency environment where already verified, run CI for changes, and keep a clear distinction between a synthetic test and an empirical model result. Do not release raw competition data, credentials, confidential materials or unapproved third-party assets. License and data rights must be confirmed before redistribution. / 검증된 환경 및 자동 검사를 유지하고 데이터·라이선스 공개 권한을 별도로 검토합니다.
