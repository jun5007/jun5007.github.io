**English** | [한국어](./README.ko.md)

# Seokjun Lee — Portfolio Website

Source repository for [Seokjun Lee's portfolio](https://jun5007.github.io/). The portfolio highlights selected applied-AI and data-science projects, competition records, one co-authored publication, and a certification. It distinguishes individual contributions from team outcomes and verified results from work that still requires reproduction.

## Language Routes

- English (default): [https://jun5007.github.io/](https://jun5007.github.io/)
- 한국어: [https://jun5007.github.io/ko/](https://jun5007.github.io/ko/)

The two pages are maintained with the same project order and factual scope. Language switches retain the current section anchor when possible.

## Featured Projects

1. **[AI CASE FILE — LLM-Powered Detective Game](https://github.com/jun5007/AI-CASE-FILE)** — An individual applied-AI system combining Qwen3-8B, QLoRA, Adaptive RAG, Qwen3-VL image observation, FastAPI, and deterministic Python case evaluation. My documented contribution includes project/system direction, experiment review, validation, documentation, and release-scope review. The repository records 434 passing server tests and 433 passing independent Windows CPU tests with one POSIX-only test excluded. The CPU experience is rule-based, not live LLM/VLM inference; a clean Linux GPU deployment and full model run require separate verification.
2. **[Exchange-Rate Sensitivity & Industry Return Analysis](https://github.com/jun5007/exchange-rate-synchronization)** — A four-person financial-data research project connecting exchange-rate sensitivity, stock clustering, industry synchronization, and next-month return forecasting. My contribution included assigned-stock data collection/preprocessing, team-data consolidation, an initial Walk-Forward forecasting prototype, joint implementation of the synchronization-aware prediction component, visualizations, and presentation materials. Related to one KSCI Summer Conference 2025 co-authored paper. The public R implementation is a portfolio reconstruction, not the complete original pipeline; source data are not included and historical performance has not been independently revalidated from this repository.
3. **[BARAM 2026 Wind Power Forecasting](https://github.com/jun5007/dacon-2026-baram-wind-forecast)** — Individual competition project forecasting wind power generation from weather forecasts and generation data. Final Private: **43rd / 985**; Public: **76th / 0.65569**. It uses physics-based features, time-ordered validation, and LightGBM ensembles. The public notebook is a post-competition reimplementation of the main ideas, not the submitted code. Trained through 2023 and tested on 2024, it scores 0.630 versus 0.518 for a wind-speed-only baseline.
4. **[Regional Asthma Medication Usage Forecasting](https://github.com/jun5007/asthma-medication-forecast)** — An individual project forecasting next-month asthma medication (R03AK) usage from Korean public data covering 17 regions and 96 months. Models were selected on data through 2023, prediction intervals were calibrated on 2024, and the final evaluation used 2025. The Ridge model reached a 2025 RMSE of 0.2681, 23.4% lower than a last-month baseline, but its 90% prediction interval covered only 75.0% of cases. AI coding tools were used for code and analysis documentation. Source data are not included, and a full pipeline rerun has not been verified.
   - **[Medical Insight AI](https://github.com/jun5007/medical-insight-ai)** — An individual project designed to answer natural-language questions about asthma medication forecasting results. The LLM can call only five allowlisted analysis tools, and pandas does the calculations. An answer is blocked when the key figures submitted by the LLM differ from the tool results, although other numbers and interpretations in the text are not checked. The public version runs on synthetic data and passes 76 automated tests in the latest public CI. The tests use a mock LLM, and answer accuracy with a real LLM has not been measured. AI coding tools were used for the code and for preparing the public version.
5. **[YouTube Topic Analysis of Samsung Electronics and SK Hynix](https://github.com/jun5007/semiconductor-youtube-topic-analysis)** — An individual course project analyzing Korean-language YouTube discussion across two semiconductor companies and four time periods. From 7,296 collected comments, 4,826 passed the final analysis filters; eight UMAP/HDBSCAN configurations were compared and 26 topics were reviewed. LLM-suggested labels were checked against keywords and representative documents. Raw comments and source price data are not redistributed, so the historical analysis is not fully reproducible from the public repository alone.
6. **[TOUCHLINE 26 — The Manager's Decision](https://github.com/jun5007/touchline-26-tactics/blob/main/README.en.md)** — An individual web project for choosing substitutions and tactics in six real 2026 World Cup Group A matches and comparing them with the real manager's decisions. It covers 13 missions, is built with Next.js and TypeScript, and passes 132 unit tests. The fit score is a custom rule-based value, not a win probability. Codex was used for code, UI, documentation, and browser checks. The project is unofficial and has no public deployment.

## Additional Public Work and Experience

- **[SpendWise AI](https://github.com/jun5007/spendwise-ai)** — A five-person team project that analyzes spending from bank transaction files and compares spending choices. I built the shared app base, including bank-file parsing and spending classification, integrated the five-person team's individual modules into one Streamlit app, fixed bugs, and handled testing. Automated tests pass on Python 3.11–3.15. It was tested only with synthetic transactions; files issued by real banks and live OpenAI calls are unverified.
- **[Generative AI Package Dependency Network Analysis](https://github.com/jun5007/genai-package-dependency-network)** — A team project using PyPI metadata, version snapshots, dependency edges, and selected package-structure records. Public outputs include 50 package profiles, 250 package-by-snapshot version rows, and 4,509 dependency edges. My contribution included data collection, analysis-method ideas, code integration, and visualizations; the team presentation was delivered by another member. The public results Notebook runs against the published CSV outputs, but the original collection and cleaning pipeline is not public.
- **[ETRI Human Understanding AI Challenge](https://github.com/jun5007/dacon-etri-human-understanding-2026)** — Individual competition participation and validation retrospective. Experiments used features from 12 sensor logs and per-target LightGBM models for seven targets. Historical records: Public 1st (0.50143), Final Private 118th/409 (0.59183), 195 submissions (account record checked 2026-12-25). Public-score-based candidate selection and an attempted label-inference experiment are documented; ranks are not evidence of generalization, an award or compliance. The public refactor has not reproduced either score. [Competition rules](https://dacon.io/competitions/official/236690/overview/rules).
- **[News, Search Trends & Stock-Market Response](https://github.com/jun5007/issue-stock-eda)** — Team EDA project. I contributed to joint data collection, completed final data consolidation, and produced the main visualizations. Original data are excluded; historical figures were reproduced from the private raw data, and the search–volume link becomes weak once stock differences and same-day volume are considered.
- **[Medication Bag Safety Check](https://github.com/jun5007/yakbongtu-check/blob/main/README_EN.md)** — Individual self-directed project organizing medication lists and preparing pharmacist questions using public Korean DUR data. Catalog lookup covers 46,850 items in the standard-code snapshot; rule-lookup status coverage is 18.1% for OTC and 57.8% for prescription items. Top-3 name retrieval: 98.4% on 900 synthetic queries; real bags, users and clinical performance unvalidated. I set the direction, tested the app and identified limitations; Claude assisted implementation and experiments.
- **[Graduation Requirements Chatbot](https://github.com/jun5007/graduation-requirements-chatbot)** — An individual project that calculates remaining graduation requirements from course records and retrieves related documents. It answers “cannot determine” instead of guessing when no rule is registered. It is a rule-based tool running on fictional rules and does not use an LLM. It includes evaluation code that measures accuracy on questions based on those fictional rules; accuracy on real university rules is unverified.
- **[Evidence-Grounded Music Recommendation Prototype](https://github.com/jun5007/ai-music-scout)** — Individual music-information retrieval and recommendation project combining Qwen3-4B, multilingual-E5 search, Python evidence validation and FastAPI. Historical original-project records document a 414,737-track metadata catalog, a 5,000-track semantic-search pilot, three GPU scenarios with 18 recommendations, and 161 passing regression tests. The public export uses a 60-track synthetic demo; human-rated quality and full-scale performance are unverified. [Experiment record](https://github.com/jun5007/ai-music-scout/blob/main/docs/EXPERIMENT_RESULTS.md).
- **GIGIL Metama — AI & Innovation Intern, June–July 2026** — Researched AI/ML approaches and used GPT and Codex to develop an ML model and Flask web demo. Demonstrated the prototype to staff, presented twice in English, and incorporated feedback. Original source code is not currently available in publishable form. Client identity, project topic, internal data, and materials remain confidential. No commercial launch or field-performance claim is made.

## Competition Records

[Official DACON profile](https://dacon.io/myprofile/538894/competition) — seven verified ranked competitions (2026-12-25).

| Repository | Official rank | Official competition |
|---|---|---|
| [ETRI Human Understanding AI](https://github.com/jun5007/dacon-etri-human-understanding-2026) | 118/409 (historical record, not an achievement) | [DACON](https://dacon.io/competitions/official/236690/overview/) |
| [2026 SKKU Multimodal AI Bias Challenge](https://github.com/jun5007/dacon-2026-multimodal-ai-bias) | 33/263 (top 12.5%) | [DACON](https://dacon.io/competitions/official/236722/overview/) |
| [2026 Samsung SCPC AI Challenge](https://github.com/jun5007/dacon-2026-samsung-scpc-ai) | 215/640 (top 33.6%) | [DACON](https://dacon.io/competitions/official/236730/overview/) |
| [BARAM 2026 Wind Power Forecasting](https://github.com/jun5007/dacon-2026-baram-wind-forecast) | 43/985 (top 4.4%) | [DACON](https://dacon.io/competitions/official/236727/overview/) |
| [2025 Newspaper & Broadcasting Reader Analysis](https://github.com/jun5007/dacon-2025-news-reader-analysis) | 13/46 (top 28.3%) | [DACON](https://dacon.io/competitions/official/236606/overview/) |
| [2026 Port AI Entity Matching](https://github.com/jun5007/dacon-2026-port-ai-matching) | 322/468 (top 68.8%) | [DACON](https://dacon.io/competitions/official/236771/overview/) |
| [2026 Deepvoice Detection](https://github.com/jun5007/dacon-2026-deepvoice-detection) | 372/480 (top 77.5%) | [DACON](https://dacon.io/competitions/official/236749/overview/) |

The live portfolio distinguishes competition outcomes from technical validation. ETRI and the [Multimodal AI Bias Challenge](https://github.com/jun5007/dacon-2026-multimodal-ai-bias) are listed as participation and validation retrospectives, not ranked achievements; their repositories retain score provenance. The overall platform rank is not promoted.

## Publication and Certification

- **Publication:** “환율 민감도 기반 클러스터링과 동조지수를 이용한 산업별 월간 수익률 예측,” *Proceedings of the KSCI Summer Conference 2025*, 33(2), 959–961. My role is **Co-author**. [DBpia record](https://www.dbpia.co.kr/journal/articleDetail?nodeId=NODE12337990)
- **Google Analytics Certification:** Issued **2026-06-12**, valid through **2027-06-12**. The certificate ID and PDF are not public.

## Site Files

- `index.html`: English default page
- `ko/index.html`: Korean page
- `styles.css`: Shared responsive styling
- `language.js`: Shared anchor-preserving language switcher
- `projects/genai-package-dependency/`: Preserved public snapshot; the standalone repository is canonical
- `docs/BILINGUAL_MAINTENANCE.md`: Checklist for keeping both language versions aligned

## Portfolio and Profiles

- [Live portfolio — English](https://jun5007.github.io/)
- [Live portfolio — 한국어](https://jun5007.github.io/ko/)
- [GitHub profile](https://github.com/jun5007)

Only projects linked from the live portfolio and intended for public review are described here. Private team repositories and confidential internship review materials are intentionally excluded.


## Application materials and visual evidence

- [One-page CV (EN)](downloads/seokjun-lee-cv-en.pdf) · [한국어](downloads/seokjun-lee-cv-ko.pdf)
- [Three-page portfolio (EN)](downloads/seokjun-lee-portfolio-en.pdf) · [한국어](downloads/seokjun-lee-portfolio-ko.pdf)
- [Evidence gallery](https://jun5007.github.io/#evidence) · [Asset provenance](assets/evidence/README.md)
- [Evaluation provenance and publication scope](docs/EVIDENCE_AND_PUBLICATION.md)

Run `python scripts/check_portfolio.py` for offline checks. The GitHub Actions workflow also runs Chromium smoke tests at desktop, tablet and mobile dimensions. To regenerate the application material HTML, run `python scripts/generate_application_materials.py`. PDF rendering uses `reportlab`, `lxml`, `pillow`, `pymupdf` and Linux DejaVu Sans fonts; run `python scripts/render_application_materials.py`. Review PDF pages visually after regeneration.

- [Engineering and research evidence map](docs/ENGINEERING_REVIEW.md): architecture, verification boundaries, and technical discussion topics across public projects.
