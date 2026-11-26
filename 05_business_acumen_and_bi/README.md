# Pillar 5: Business Acumen, BI & Product Strategy

Technical accuracy only creates enterprise value when translated into operational KPIs, unit economics, risk thresholds, and clear executive narratives.

## Modules

1. **[`01_bi_sql_and_tableau_case_study/`](01_bi_sql_and_tableau_case_study/)**
   - Origin: `mmo_bi_role-main`
   - SQL case study executed via `sparklyr` (`MMO_BI_SQL.Rmd`, `Interview Table(SQL)_*.csv`, `SQL Questions.md`) paired with an interactive Tableau executive deliverable (`mmo_bi.twbx`, `Interview Sample Data (Tableau).csv`, `Tableau Request.md`).
2. **[`02_ml_roi_and_executive_storytelling/`](02_ml_roi_and_executive_storytelling/)**
   - Connects directly to the **Cohere Pets Prior Authorization ML Case Study** ([`../03_machine_learning/04_production_case_study_cohere_pets/cohere-pets-slides.md`](../03_machine_learning/04_production_case_study_cohere_pets/cohere-pets-slides.md) & `business_impact.png`).
   - Includes a complete, runnable **ML Business Case & Threshold ROI Simulator** (`roi_calculator.py` + `test_roi_calculator.py`) that converts precision/recall operating points, manual review costs, and false-approval error costs into net annual dollar impact and payback period.

## Core Business Competencies

- **Problem Framing**: Translating ambiguous stakeholder pain points into measurable target metrics and guardrails.
- **Unit Economics of ML**: Modeling expected value $E[V] = P(\text{TP})B_{\text{TP}} - P(\text{FP})C_{\text{FP}} - P(\text{FN})C_{\text{FN}}$ across operating thresholds.
- **Build vs. Buy & SaaS Viability**: Evaluating inference/maintenance TCO, latency SLAs, and productization pathways.
