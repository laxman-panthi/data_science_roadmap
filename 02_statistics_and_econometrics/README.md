# Pillar 2: Statistics, Econometrics & Time Series

Rigorous statistical thinking underpins causal reasoning, uncertainty quantification, and valid experimental/observational inference.

## Modules

1. **[`01_tidy_data_and_exploratory_stats/`](01_tidy_data_and_exploratory_stats/)**
   - Origin: `R-tidyData-Variance-master` + `MIS64037_HW_LPANTHI-master` (`HW1`)
   - Baltimore Police Department crime records (`CrimeData.csv`): missing-value normalization, tidy grouping (`dplyr`), dispersion/variance summaries, and contingency cross-tabs.
2. **[`02_linear_regression_and_imputation/`](02_linear_regression_and_imputation/)**
   - Origin: `R-LinearRegression-master` + `MIS64037_HW_LPANTHI-master` (`HW2`, `HW3`)
   - US College Scorecard dataset (`HW2.csv`): predicting median graduate debt under heavy missingness using `mice` multiple imputation, multicollinearity/variable selection, residual diagnostics, and dimensionality reduction (`HW3`).
3. **[`03_categorical_data_and_glms/`](03_categorical_data_and_glms/)**
   - Origin: `Categorical_Data_Analysis-main` (`ANLY 545`)
   - Contingency tables, odds ratios, mosaic plots, log-linear models, Poisson/binomial GLMs, and `Group_Lab_1` (`survey_responses.csv`).
4. **[`04_time_series_and_forecasting/`](04_time_series_and_forecasting/)**
   - Origin: `Time_Series_And_Forecasting-main` (`ANLY 565`)
   - Classical decomposition (`Assignment1.Rmd` on gold/oil/yen `goy.csv`), stationarity & ARIMA/SARIMA (`Assignment2.Rmd`), ARCH/GARCH volatility (`Assignment3.Rmd`, `Assignment4.Rmd`), macroeconomic forecasting (`Inflation.csv`, `ffrategdp.csv`, `Daily_Demand_Forecasting_Orders.csv`), and `finalproject_codes.Rmd` / `finalproject_report.qmd` + `Presentation.txt`.

## Next-Level Extensions (Modern Practice)

- **Causal Inference & Experimentation**: Cuped variance reduction, Difference-in-Differences, propensity score weighting, and sequential A/B testing boundaries.
- **Bayesian & Conformal Uncertainty**: Hierarchical GLMs (`PyMC`/`Stan`) and distribution-free conformal prediction intervals for forecasting.
