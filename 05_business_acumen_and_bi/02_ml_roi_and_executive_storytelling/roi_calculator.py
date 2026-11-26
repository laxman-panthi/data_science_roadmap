"""Threshold-to-dollar ROI simulator for classification-driven workflow automation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List


@dataclass(frozen=True)
class BusinessUnitEconomics:
    """Cost and benefit parameters for an automated decision workflow."""

    annual_volume: int
    manual_review_cost_usd: float
    false_auto_approval_cost_usd: float
    false_manual_escalation_cost_usd: float
    build_cost_usd: float
    annual_infra_maintenance_usd: float

    def validate(self) -> None:
        if self.annual_volume <= 0:
            raise ValueError("annual_volume must be positive")
        for field_name in (
            "manual_review_cost_usd",
            "false_auto_approval_cost_usd",
            "false_manual_escalation_cost_usd",
            "build_cost_usd",
            "annual_infra_maintenance_usd",
        ):
            if getattr(self, field_name) < 0:
                raise ValueError(f"{field_name} cannot be negative")


@dataclass(frozen=True)
class ThresholdOperatingPoint:
    """Observed classifier confusion rates at a chosen probability threshold."""

    threshold: float
    true_positive_rate_of_total: float
    false_positive_rate_of_total: float
    false_negative_rate_of_total: float

    def validate(self) -> None:
        if not 0.0 <= self.threshold <= 1.0:
            raise ValueError("threshold must be between 0.0 and 1.0")
        total = (
            self.true_positive_rate_of_total
            + self.false_positive_rate_of_total
            + self.false_negative_rate_of_total
        )
        if any(
            x < 0.0 or x > 1.0
            for x in (
                self.true_positive_rate_of_total,
                self.false_positive_rate_of_total,
                self.false_negative_rate_of_total,
            )
        ):
            raise ValueError("operating rates must be within [0.0, 1.0]")
        if total > 1.0 + 1e-9:
            raise ValueError("sum of TP, FP, and FN population shares cannot exceed 1.0")


@dataclass(frozen=True)
class ROISummary:
    """Financial projection for a single model operating threshold."""

    threshold: float
    auto_approval_share: float
    gross_labor_savings_usd: float
    error_cost_usd: float
    net_annual_benefit_usd: float
    first_year_roi_pct: float
    payback_months: float


def evaluate_operating_point(
    econ: BusinessUnitEconomics,
    point: ThresholdOperatingPoint,
) -> ROISummary:
    """Computes annual unit-economic impact for a candidate probability threshold."""
    econ.validate()
    point.validate()

    auto_share = point.true_positive_rate_of_total + point.false_positive_rate_of_total
    tp_volume = econ.annual_volume * point.true_positive_rate_of_total
    fp_volume = econ.annual_volume * point.false_positive_rate_of_total
    fn_volume = econ.annual_volume * point.false_negative_rate_of_total

    gross_savings = tp_volume * econ.manual_review_cost_usd
    fp_cost = fp_volume * econ.false_auto_approval_cost_usd
    fn_cost = fn_volume * econ.false_manual_escalation_cost_usd
    total_error_cost = fp_cost + fn_cost

    net_annual_benefit = gross_savings - total_error_cost - econ.annual_infra_maintenance_usd
    total_first_year_cost = econ.build_cost_usd + econ.annual_infra_maintenance_usd

    if total_first_year_cost == 0:
        first_year_roi_pct = float("inf") if net_annual_benefit > 0 else 0.0
    else:
        first_year_roi_pct = ((net_annual_benefit - econ.build_cost_usd) / total_first_year_cost) * 100.0

    if net_annual_benefit <= 0:
        payback_months = float("inf")
    else:
        payback_months = (econ.build_cost_usd / net_annual_benefit) * 12.0

    return ROISummary(
        threshold=point.threshold,
        auto_approval_share=round(auto_share, 4),
        gross_labor_savings_usd=round(gross_savings, 2),
        error_cost_usd=round(total_error_cost, 2),
        net_annual_benefit_usd=round(net_annual_benefit, 2),
        first_year_roi_pct=round(first_year_roi_pct, 2),
        payback_months=round(payback_months, 2),
    )


def select_optimal_threshold(
    econ: BusinessUnitEconomics,
    candidates: Iterable[ThresholdOperatingPoint],
) -> ROISummary:
    """Selects the operating threshold that maximizes net annual dollar benefit."""
    summaries: List[ROISummary] = [evaluate_operating_point(econ, pt) for pt in candidates]
    if not summaries:
        raise ValueError("candidates must contain at least one operating point")
    return max(summaries, key=lambda s: s.net_annual_benefit_usd)


if __name__ == "__main__":
    # Illustrative prior-authorization unit economics aligned with Cohere Pets scale
    cohere_econ = BusinessUnitEconomics(
        annual_volume=85_000,
        manual_review_cost_usd=20.0,
        false_auto_approval_cost_usd=180.0,
        false_manual_escalation_cost_usd=2.0,
        build_cost_usd=180_000.0,
        annual_infra_maintenance_usd=36_000.0,
    )
    sweep = [
        ThresholdOperatingPoint(0.50, 0.78, 0.09, 0.07),
        ThresholdOperatingPoint(0.75, 0.74, 0.02, 0.11),
        ThresholdOperatingPoint(0.90, 0.62, 0.005, 0.23),
    ]
    best = select_optimal_threshold(cohere_econ, sweep)
    print(f"Optimal threshold: {best.threshold} | Net annual benefit: ${best.net_annual_benefit_usd:,.2f} | Payback: {best.payback_months} mo")
