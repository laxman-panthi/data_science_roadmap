# ML ROI & Executive Storytelling

Bridges model evaluation metrics (precision, recall, automation rate) with unit economics, payback period, and executive decision-making.

## Featured Production Case Study

- **Cohere Pets Prior Authorization ML**:
  - Executive Deck: [`../../03_machine_learning/04_production_case_study_cohere_pets/cohere-pets-slides.md`](../../03_machine_learning/04_production_case_study_cohere_pets/cohere-pets-slides.md)
  - Business Impact Visualization: [`../../03_machine_learning/04_production_case_study_cohere_pets/business_impact.png`](../../03_machine_learning/04_production_case_study_cohere_pets/business_impact.png)
  - Notebook Analysis: [`../../03_machine_learning/04_production_case_study_cohere_pets/cohere_pets_analysis.ipynb`](../../03_machine_learning/04_production_case_study_cohere_pets/cohere_pets_analysis.ipynb)

## Threshold-to-Dollar ROI Simulator (`roi_calculator.py`)

Translates classification confusion matrices across probability thresholds into net annual dollar impact, ROI %, and payback period.

```bash
python3 05_business_acumen_and_bi/02_ml_roi_and_executive_storytelling/roi_calculator.py
python3 -m unittest discover -s 05_business_acumen_and_bi/02_ml_roi_and_executive_storytelling -p "test_*.py" -v
```
