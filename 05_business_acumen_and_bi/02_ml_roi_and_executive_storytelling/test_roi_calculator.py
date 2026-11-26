import math
import unittest

from roi_calculator import (
    BusinessUnitEconomics,
    ThresholdOperatingPoint,
    evaluate_operating_point,
    select_optimal_threshold,
)


class TestROICalculator(unittest.TestCase):
    def setUp(self) -> None:
        self.econ = BusinessUnitEconomics(
            annual_volume=100_000,
            manual_review_cost_usd=20.0,
            false_auto_approval_cost_usd=200.0,
            false_manual_escalation_cost_usd=5.0,
            build_cost_usd=150_000.0,
            annual_infra_maintenance_usd=50_000.0,
        )

    def test_evaluate_operating_point_computes_net_benefit_and_payback(self) -> None:
        point = ThresholdOperatingPoint(
            threshold=0.80,
            true_positive_rate_of_total=0.70,
            false_positive_rate_of_total=0.02,
            false_negative_rate_of_total=0.10,
        )
        summary = evaluate_operating_point(self.econ, point)
        # Gross savings: 70,000 * 20 = 1,400,000
        # Error cost: (2,000 * 200) + (10,000 * 5) = 450,000
        # Net annual benefit: 1,400,000 - 450,000 - 50,000 = 900,000
        self.assertEqual(summary.gross_labor_savings_usd, 1_400_000.0)
        self.assertEqual(summary.error_cost_usd, 450_000.0)
        self.assertEqual(summary.net_annual_benefit_usd, 900_000.0)
        self.assertEqual(summary.payback_months, 2.0)

    def test_select_optimal_threshold_prefers_lower_fp_when_fp_cost_is_high(self) -> None:
        aggressive = ThresholdOperatingPoint(0.50, 0.78, 0.10, 0.02)
        calibrated = ThresholdOperatingPoint(0.85, 0.72, 0.01, 0.08)
        best = select_optimal_threshold(self.econ, [aggressive, calibrated])
        self.assertEqual(best.threshold, 0.85)

    def test_unprofitable_model_reports_infinite_payback(self) -> None:
        bad_point = ThresholdOperatingPoint(0.20, 0.10, 0.25, 0.50)
        summary = evaluate_operating_point(self.econ, bad_point)
        self.assertLess(summary.net_annual_benefit_usd, 0.0)
        self.assertTrue(math.isinf(summary.payback_months))

    def test_invalid_inputs_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_operating_point(
                self.econ,
                ThresholdOperatingPoint(1.5, 0.5, 0.1, 0.1),
            )
        with self.assertRaises(ValueError):
            evaluate_operating_point(
                self.econ,
                ThresholdOperatingPoint(0.5, 0.6, 0.3, 0.3),
            )


if __name__ == "__main__":
    unittest.main()
