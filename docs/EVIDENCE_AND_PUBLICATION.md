# Evaluation evidence and publication scope / 평가 근거 및 공개 범위

| Project | Existing evidence | Scope |
|---|---|---|
| [AI CASE FILE](https://github.com/jun5007/AI-CASE-FILE) | Recall@3: 62.5% → 84.375%, 16 queries | Internal small evaluation; GPU rerun unverified / 소규모 내부 평가, GPU 재실행 미검증 |
| [Asthma forecast](https://github.com/jun5007/asthma-medication-forecast/blob/main/docs/final_test_2025_results.md) | 2025 holdout RMSE 0.2681 | 23.4% below persistence; seasonal advantage uncertain / 직전 달 기준 대비 개선, 계절 기준 우위 불확실 |
| [BARAM](https://github.com/jun5007/dacon-2026-baram-wind-forecast) | Final Private 43/985 | Public notebook reconstructed after competition / 대회 후 재구성 |
| [Graduation chatbot](https://github.com/jun5007/graduation-requirements-chatbot) | 17/22 vs 6/22 top-1 retrieval | AI-authored questions; fictional rules / AI 작성 질문, 가상 규정 |
| [Medical Insight AI](https://github.com/jun5007/medical-insight-ai) | Synthetic tool-call demo and automated tests | Live LLM accuracy unmeasured / 실제 LLM 정확도 미측정 |

Do not equate rankings with local validation or software tests with model accuracy. Training curves, checkpoints, additional metrics and real-world outcomes are not asserted without source evidence.

순위와 로컬 검증, 소프트웨어 테스트와 모델 정확도를 구분한다. 근거가 없는 학습 곡선, 체크포인트, 추가 성능 및 실사용 성과는 작성하지 않는다.

## Release constraints / 공개 기준

- Existing public assets only; [asset provenance](../assets/evidence/README.md). No new third-party assets. / 공개 근거만 사용한다.
- No competition raw data, submission CSVs, credentials, client/internal information or identifiable personal records. / 대회 원본 데이터, 제출 CSV, 인증정보, 고객·내부 자료, 개인정보를 공개하지 않는다.
- Repo visibility is unchanged. Public viewing does not itself grant broad redistribution rights. No blanket open-source license is added here; confirm ownership, team permission and third-party terms per repository before assigning one. / 공개 상태를 변경하지 않는다. 공개 열람과 재배포 허가는 다르다. 권리 확인 없이 일괄 오픈소스 라이선스를 추가하지 않는다.
