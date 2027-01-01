[English](./README.md) | **한국어**

# 이석준 — 포트폴리오 웹사이트

[이석준의 포트폴리오](https://jun5007.github.io/ko/) 소스 저장소입니다. 응용 AI와 데이터사이언스 프로젝트, 경진대회 기록, 공동저자 논문 1편, 자격 정보를 소개합니다. 팀 성과와 개인 기여, 검증된 결과와 추가 재현이 필요한 부분을 구분합니다.

## 언어별 경로

- English (기본): [https://jun5007.github.io/](https://jun5007.github.io/)
- 한국어: [https://jun5007.github.io/ko/](https://jun5007.github.io/ko/)

두 페이지는 프로젝트 순서와 사실 범위를 일치시켜 관리합니다. 언어 전환 시 가능한 경우 현재 섹션 위치를 유지합니다.

## 주요 프로젝트

1. **[AI CASE FILE — LLM 기반 추리 게임](https://github.com/jun5007/AI-CASE-FILE)** — Qwen3-8B, QLoRA, Adaptive RAG, Qwen3-VL 이미지 관찰, FastAPI, Python 결정론적 사건 판정을 결합한 개인 응용 AI 시스템입니다. 프로젝트·시스템 방향 설정, 실험 결과 검토, 검증, 문서화, 공개 범위 점검을 담당했습니다. 저장소에는 서버 테스트 434개 통과 기록과 독립 Windows CPU 테스트 433개 통과 및 POSIX 전용 테스트 1개 제외 기록이 있습니다. CPU 체험은 실제 LLM/VLM 추론이 아닌 규칙 기반입니다. 새 Linux GPU 환경의 전체 모델 실행은 별도 검증이 필요합니다.
2. **[환율 민감도 기반 클러스터링과 산업별 월간 수익률 예측](https://github.com/jun5007/exchange-rate-synchronization)** — 환율 민감도, 종목 군집화, 산업 간 동조 정보, 다음 달 수익률 예측을 연결한 4인 금융 데이터 연구입니다. 담당 종목 데이터 수집·전처리, 팀 데이터 통합, 초기 Walk-Forward 예측 프로토타입, 이민성과 동조 정보 기반 예측 파트 공동 구현, 시각화 및 발표자료 작업에 참여했습니다. KSCI 2025 하계학술대회 논문 공동저자입니다. 공개 R 코드는 포트폴리오용 재구성 구현이며 원 연구 파이프라인 전체가 아닙니다. 원본 데이터가 없어 공개 저장소만으로 과거 성능을 재검증할 수 없습니다.
3. **[BARAM 2026 풍력발전량 예측](https://github.com/jun5007/dacon-2026-baram-wind-forecast)** — 기상 예보와 발전 자료로 풍력발전량을 예측한 개인 참가 프로젝트입니다. Final Private **43위 / 985**, Public **76위 / 0.65569**를 기록했습니다. 물리 변수, 시간 순서 검증, LightGBM 앙상블을 사용했습니다. 공개 Notebook은 제출 코드가 아니라 핵심 아이디어를 대회 후 다시 구현한 버전입니다. 2023년까지 학습하고 2024년을 예측한 점수는 0.630으로 풍속만 쓴 기준선 0.518보다 높았습니다.
4. **[지역별 천식 의약품 사용량 예측](https://github.com/jun5007/asthma-medication-forecast)** — 공공데이터 17개 시도 × 96개월을 합쳐 다음 달 천식 치료 의약품(R03AK) 사용량을 예측한 개인 프로젝트입니다. 2023년까지의 자료로 모델을 고르고 2024년으로 예측구간을 보정한 뒤 2025년으로 평가했습니다. Ridge 모델의 2025년 RMSE는 0.2681로 직전 달 값 대비 23.4% 낮았지만, 90% 예측구간의 실제 적중률은 75.0%에 그쳤습니다. 코드 작성과 분석 문서 정리에 AI 코딩 도구를 사용했습니다. 원자료는 포함하지 않으며 전체 파이프라인 재실행은 검증하지 않았습니다.
   - **[Medical Insight AI](https://github.com/jun5007/medical-insight-ai)** — 천식 의약품 사용량 예측 결과를 자연어 질문으로 조회하도록 설계한 개인 프로젝트입니다. LLM은 허용된 분석 도구 5개만 호출할 수 있고, 계산은 pandas가 맡습니다. LLM이 제출한 핵심 수치가 도구 결과와 다르면 답변을 차단하지만, 문장 속 다른 숫자나 해석까지 확인하지는 않습니다. 공개본은 가상 데이터로 실행되며 최신 공개 CI에서 자동 테스트 76개를 통과했습니다. 테스트에는 모의 LLM을 사용했고 실제 LLM의 답변 정확도는 측정하지 않았습니다. 코드 작성과 공개용 정리에 AI 코딩 도구를 사용했습니다.
5. **[삼성전자·SK하이닉스 YouTube 담론 토픽 분석](https://github.com/jun5007/semiconductor-youtube-topic-analysis)** — 두 반도체 기업과 네 시기의 한국어 YouTube 댓글을 분석한 개인 수업 프로젝트입니다. 수집 댓글 7,296개 중 4,826개를 최종 분석에 사용했고, UMAP/HDBSCAN 8개 설정을 비교해 26개 토픽을 검토했습니다. LLM이 제안한 레이블을 키워드와 대표 문서로 확인했습니다. 원문 댓글과 주가 원본은 재배포하지 않아 공개 저장소만으로 당시 분석을 완전히 재현할 수 없습니다.
6. **[TOUCHLINE 26 — 월드컵 감독의 선택](https://github.com/jun5007/touchline-26-tactics)** — 2026 월드컵 A조의 실제 6경기에서 교체와 전술을 고르고 실제 감독의 선택과 비교하는 개인 웹 프로젝트입니다. Next.js와 TypeScript로 미션 13개를 구현했고 단위 테스트 132개를 통과했습니다. 적합도는 직접 정한 규칙값이며 승률이 아닙니다. 코드·화면·문서 작성과 화면 점검에 Codex를 사용했습니다. 비공식 프로젝트이며 공개 배포 주소는 없습니다.

## 추가 공개 작업 및 경험

- **[SpendWise AI](https://github.com/jun5007/spendwise-ai)** — 은행 거래 파일로 소비를 분석하고 지출 선택을 비교하는 5인 팀 프로젝트입니다. 은행 파일 읽기와 소비 분류 등 앱의 공통 기반을 만들고, 5인 팀의 개별 기능를 하나의 Streamlit 앱으로 통합했으며, 오류 수정과 테스트를 담당했습니다. 자동 테스트는 Python 3.11~3.15에서 통과했습니다. 가상 거래로만 검증했고 실제 은행 발급 파일과 실제 OpenAI 호출은 확인하지 않았습니다.
- **[생성형 AI 패키지 의존성 네트워크 분석](https://github.com/jun5007/genai-package-dependency-network)** — PyPI 메타데이터, 버전 스냅샷, 의존성 관계와 일부 패키지 구조 기록을 이용한 팀 프로젝트입니다. 공개 결과는 패키지 50개, 패키지별 스냅샷 250행, 의존성 관계 4,509건입니다. 데이터 수집, 분석 방법 제안, 팀 코드 통합, 시각화를 담당했으며 팀 발표는 다른 팀원이 진행했습니다. 공개 CSV 기반 결과 분석 Notebook은 실행할 수 있지만 원본 수집·정제 파이프라인은 공개하지 않았습니다.
- **[DACON ETRI 휴먼이해 인공지능 챌린지](https://github.com/jun5007/dacon-etri-human-understanding-2026)** — 개인 참가 및 검증 회고. 12종 센서 로그로 특성을 만들고 7개 타깃별 LightGBM 모델을 실험했습니다. 기록된 과거 결과는 Public 1위(0.50143), Final Private 118위/409(0.59183), 제출 195회입니다(2026-12-25 공식 계정 확인 기록). Public 점수에 의존한 후보 선택과 정답 추정 시도가 기록되어 있으므로 순위는 모델 일반화 성능·수상·규정 적합성의 근거로 제시하지 않습니다. 공개 코드는 대회 후 재구성본이며 두 점수를 재현하지 않았습니다. [대회 규정](https://dacon.io/competitions/official/236690/overview/rules).
- **[뉴스·검색량과 주식시장 반응 분석](https://github.com/jun5007/issue-stock-eda)** — 팀 EDA 프로젝트입니다. 공동 데이터 수집에 참여하고 최종 데이터 통합과 주요 시각화를 담당했습니다. 원본 데이터는 제외했으며 과거 수치는 비공개 원자료로 재현했습니다. 검색량과 거래량의 관계는 종목 차이와 당일 거래량을 고려하면 약해집니다.
- **[약봉투 통합 안전 점검](https://github.com/jun5007/yakbongtu-check)** — 공공 DUR 데이터 기반 약 목록 정리·상담 준비용 개인 학습 프로젝트. 표준코드 스냅샷 46,850품목의 이름을 검색하며, 규칙 유무를 확인할 수 있는 비율은 일반 18.1%, 전문 57.8%. 합성 오류 900개에서 이름 검색 Top-3 98.4%; 실제 약봉투·사용자 및 임상 성능 미검증. 주제·사용성 검토·개선 방향은 본인, 구현·실험은 Claude 지원.
- **[졸업요건 챗봇](https://github.com/jun5007/graduation-requirements-chatbot)** — 학번과 이수내역으로 남은 졸업요건을 계산하고 관련 문서를 찾아 주는 개인 프로젝트입니다. 등록된 근거가 없는 기준은 추측하지 않고 판단 불가로 답합니다. 가상 규정으로 실행되는 규칙 기반 도구이며 LLM은 사용하지 않습니다. 가상 규정으로 만든 문항으로 정확도를 재는 평가 코드를 제공하며, 실제 학교 규정에서의 정확도는 검증하지 않았습니다.
- **[근거 검증형 음악 추천 실험](https://github.com/jun5007/ai-music-scout)** — 자연어 취향, Qwen3-4B, multilingual-E5 검색, Python 근거 검증, FastAPI를 결합한 개인 음악 정보 검색·추천 프로젝트. 과거 원본 실험에서 414,737곡 메타데이터 카탈로그 구축, 5,000곡 의미 검색 파일럿, GPU 3개 시나리오·18곡 추천 실행, 회귀 테스트 161개 통과 기록. 공개본은 합성 60곡 데모이며 실제 사용자 추천 품질·전체 규모 성능은 미검증. [실험 기록](https://github.com/jun5007/ai-music-scout/blob/main/docs/EXPERIMENT_RESULTS.md).
- **GIGIL Metama — AI & Innovation 인턴, 2026년 6–7월** — AI/ML 접근법을 조사하고 GPT·Codex를 활용해 머신러닝 모델 및 Flask 웹 데모를 개발했습니다. 직원 대상 시연과 두 차례 영어 발표를 진행하고 피드백을 반영했습니다. 원본 코드는 현재 공개할 수 있는 형태로 확보되지 않았습니다. 고객사, 프로젝트 주제, 내부 데이터와 자료는 비공개이며 상용 출시나 현장 성능을 주장하지 않습니다.

## 경진대회 기록

[DACON 공식 프로필 (리하르)](https://dacon.io/myprofile/538894/competition) — 2026-12-25 확인된 공식 순위 등록 대회 7개.

| 저장소 | 공식 순위 | 공식 대회 |
|---|---|---|
| [ETRI 휴먼이해 인공지능](https://github.com/jun5007/dacon-etri-human-understanding-2026) | 118/409 (과거 기록·성과 평가 제외) | [DACON](https://dacon.io/competitions/official/236690/overview/) |
| [2026 성균관대 멀티모달 AI Bias](https://github.com/jun5007/dacon-2026-multimodal-ai-bias) | 33/263 (상위 12.5%) | [DACON](https://dacon.io/competitions/official/236722/overview/) |
| [2026 삼성 SCPC AI 챌린지](https://github.com/jun5007/dacon-2026-samsung-scpc-ai) | 215/640 (상위 33.6%) | [DACON](https://dacon.io/competitions/official/236730/overview/) |
| [BARAM 2026 풍력발전량 예측](https://github.com/jun5007/dacon-2026-baram-wind-forecast) | 43/985 (상위 4.4%) | [DACON](https://dacon.io/competitions/official/236727/overview/) |
| [신문과 방송 독자 데이터 분석](https://github.com/jun5007/dacon-2025-news-reader-analysis) | 13/46 (상위 28.3%) | [DACON](https://dacon.io/competitions/official/236606/overview/) |
| [선박 식별 매칭](https://github.com/jun5007/dacon-2026-port-ai-matching) | 322/468 (상위 68.8%) | [DACON](https://dacon.io/competitions/official/236771/overview/) |
| [딥보이스 탐지](https://github.com/jun5007/dacon-2026-deepvoice-detection) | 372/480 (상위 77.5%) | [DACON](https://dacon.io/competitions/official/236749/overview/) |

웹사이트에서는 대회 기록과 기술 검증을 구분합니다. ETRI 및 [멀티모달 AI Bias 챌린지](https://github.com/jun5007/dacon-2026-multimodal-ai-bias)는 순위 성과가 아닌 참가 및 검증 회고로 소개하며 점수 출처는 각 저장소에 남깁니다. 전체 플랫폼 순위는 대표 성과로 사용하지 않습니다.

## 논문 및 자격 정보

- **논문:** “환율 민감도 기반 클러스터링과 동조지수를 이용한 산업별 월간 수익률 예측,” *한국컴퓨터정보학회 2025 하계학술대회 논문집*, 33(2), 959–961. 이석준의 역할은 **공동저자(Co-author)**입니다. [DBpia 논문 정보](https://www.dbpia.co.kr/journal/articleDetail?nodeId=NODE12337990)
- **Google Analytics Certification:** **2026-06-12** 발급, **2027-06-12**까지 유효합니다. 인증서 ID와 PDF는 공개하지 않습니다.

## 사이트 파일

- `index.html`: 영어 기본 페이지
- `ko/index.html`: 한국어 페이지
- `styles.css`: 공통 반응형 스타일
- `language.js`: 섹션 위치를 유지하는 공통 언어 전환 스크립트
- `projects/genai-package-dependency/`: 보존된 공개 스냅샷이며 독립 저장소를 기준으로 사용
- `docs/BILINGUAL_MAINTENANCE.md`: 양쪽 언어 버전을 함께 관리하기 위한 체크리스트

## 포트폴리오 및 프로필

- [실제 포트폴리오 — English](https://jun5007.github.io/)
- [실제 포트폴리오 — 한국어](https://jun5007.github.io/ko/)
- [GitHub 프로필](https://github.com/jun5007)

실제 웹사이트에서 공개 검토 대상으로 연결한 프로젝트만 여기에 소개합니다. 비공개 팀 저장소와 기밀 인턴십 검토 자료는 의도적으로 제외합니다.


## 지원 자료 및 시각적 근거

- [1페이지 이력서(한국어)](downloads/seokjun-lee-cv-ko.pdf) · [English](downloads/seokjun-lee-cv-en.pdf)
- [3페이지 포트폴리오(한국어)](downloads/seokjun-lee-portfolio-ko.pdf) · [English](downloads/seokjun-lee-portfolio-en.pdf)
- [실제 프로젝트 근거 갤러리](https://jun5007.github.io/ko/#evidence) · [이미지 출처](assets/evidence/README.md)
- [평가 근거 및 공개 범위](docs/EVIDENCE_AND_PUBLICATION.md)

`python scripts/check_portfolio.py`로 로컬 링크, 언어별 구조를 확인한다. GitHub Actions에서는 데스크톱·태블릿·모바일 Chromium 검사도 실행한다. 지원 자료 HTML은 `python scripts/generate_application_materials.py`로 생성한다. PDF 생성은 Linux DejaVu Sans 글꼴 및 `reportlab`, `lxml`, `pillow`, `pymupdf`가 필요하며 `python scripts/render_application_materials.py`를 실행한다. 재생성 후 PDF를 육안 확인한다.

- [개발·연구 근거 지도](docs/ENGINEERING_REVIEW.md): 공개 프로젝트별 아키텍처, 검증 범위와 기술 토론 질문.
