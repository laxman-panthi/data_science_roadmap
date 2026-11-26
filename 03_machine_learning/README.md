# Pillar 3: Machine Learning & Predictive Modeling

Progression from classical supervised/unsupervised algorithms to calibrated, business-aligned production ML systems.

## Modules

1. **[`01_supervised_classification/`](01_supervised_classification/)**
   - Origin: `MSA_Machine_Learning-main` (`iris_inclass.Rmd`, `lab1/`, `lab2/`)
   - Decision trees (`C5.0`), KNN, Naive Bayes, and `caret` model evaluation across `credit.csv`, `creditData.csv`, `letterdata.csv`, `whitewines.csv`, and `OnlineNewsPopularity.csv`, with reconstructed Quarto slides (`lab2/lab2.qmd`) and Markdown prompts/papers (`Laboratory1Classification.md`, `Laboratory2.md`, `caret.md`).
   - *Note*: Duplicate copies of `OnlineNewsPopularity.csv` from `lab2` were moved to `99_archive/duplicated_raw_artifacts/` to eliminate 23 MB of redundancy; `lab1/OnlineNewsPopularity.csv` is the canonical copy.
2. **[`02_unsupervised_clustering_and_pca/`](02_unsupervised_clustering_and_pca/)**
   - Origin: `MSA_Machine_Learning-main/lab3`
   - K-Means, hierarchical clustering, optimal-k determination (`NbClust`), and PCA on `Wholesale.csv` and `Wine.csv`, plus reconstructed prompt Markdowns (`LAB 3.md`, `Laboratory 3.md`, `TEST 1.md`).
3. **[`03_end_to_end_absenteeism_project/`](03_end_to_end_absenteeism_project/)**
   - Origin: `MSA_Machine_Learning-main/finalproject`
   - Group 2 capstone (`Code_ANLY530_Group2.Rmd`, `FinalReport_ANLY530_Group2.qmd`, `CourseProject.md`, `PPT_ANLY530_Group2.txt`): KNN, Linear/RBF SVM, Naive Bayes, Decision Tree, and Random Forest feature importance on `Absenteeism_at_work.csv`.
4. **[`04_production_case_study_cohere_pets/`](04_production_case_study_cohere_pets/)**
   - Origin: `Cohere_Health-main`
   - End-to-end healthcare prior-authorization ML system (`Cohere_Health_DS_Case_Study.md`, `cohere_pets_analysis.ipynb`, `data/`, `model_predictions.csv`, ROC/PR curves, calibration/feature importance plots, and executive slide deck `cohere-pets-slides.md` projecting **\$1.2M annual savings** via 80% auto-approval automation).

## Next-Level Extensions (Modern Practice)

- **Calibration & Asymmetric Loss**: Optimizing decision thresholds against expected business cost rather than default `0.5` accuracy.
- **Drift & Monitoring**: Population Stability Index (PSI), delayed-label feedback loops, and shadow deployments.
