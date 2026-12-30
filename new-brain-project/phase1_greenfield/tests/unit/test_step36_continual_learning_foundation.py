import unittest
from dataclasses import FrozenInstanceError, replace
from datetime import datetime, timedelta, timezone
from decimal import Decimal, Overflow, localcontext
from unittest.mock import patch

from baby_brain.step36_continual_learning_foundation import (
    ComparisonStatus,
    GateStatus,
    KnowledgeTier,
    MeasurementReference,
    Operation,
    ScoreDirection,
    SkillRetentionRecord,
    Step36ContractError,
    TrustStatus,
    check_operation,
    compare_retention,
)


class Step36FoundationTests(unittest.TestCase):
    def setUp(self) -> None:
        now = datetime.now(timezone.utc)
        self.before = MeasurementReference(
            "before", "skill-1", 1, "dataset-1", 1, "metric-1", 1,
            ScoreDirection.HIGHER_IS_BETTER, Decimal("100"), now,
        )
        self.after = replace(
            self.before, reference_id="after", value=Decimal("96"),
            recorded_at_utc=now + timedelta(seconds=1),
        )
        self.record = SkillRetentionRecord(
            "skill-1", 1, KnowledgeTier.A, self.before, self.after
        )

    def test_exact_threshold_and_nearby_values_are_distinct(self) -> None:
        cases = (
            ("94.99999999999999999999999999999", ComparisonStatus.BELOW_95_UNVERIFIED),
            ("95", ComparisonStatus.EQUAL_95_UNVERIFIED),
            ("95.00000000000000000000000000001", ComparisonStatus.ABOVE_95_UNVERIFIED),
        )
        with localcontext() as context:
            context.prec = 5
            for value, expected in cases:
                with self.subTest(value=value):
                    record = replace(self.record, after=replace(self.after, value=Decimal(value)))
                    result = compare_retention(record)
                    self.assertEqual(result.status, expected)
                    self.assertEqual(result.reason_code, "STEP36_ARITHMETIC_ONLY")
                    self.assertEqual(result.trust, TrustStatus.UNKNOWN)

    def test_missing_skill_and_measurement_fields_are_not_evaluable(self) -> None:
        for name in ("skill_id", "skill_version", "tier", "before", "after"):
            with self.subTest(field=name):
                result = compare_retention(replace(self.record, **{name: None}))
                self.assertEqual(result.status, ComparisonStatus.NOT_EVALUABLE)
                self.assertEqual(result.trust, TrustStatus.UNKNOWN)
        for name in (
            "reference_id", "skill_id", "skill_version", "dataset_id", "dataset_version",
            "metric_id", "metric_version", "direction", "value", "recorded_at_utc",
        ):
            with self.subTest(measurement_field=name):
                after = replace(self.after, **{name: None})
                result = compare_retention(replace(self.record, after=after))
                self.assertEqual(result.status, ComparisonStatus.NOT_EVALUABLE)
                self.assertEqual(result.reason_code, "STEP36_MEASUREMENT_UNKNOWN")

    def test_wrong_skill_version_dataset_or_metric_is_not_compared(self) -> None:
        cases = (
            ("skill_id", "other"), ("skill_version", 2),
            ("dataset_id", "other"), ("dataset_version", 2),
            ("metric_id", "other"), ("metric_version", 2),
            ("direction", ScoreDirection.LOWER_IS_BETTER),
        )
        for name, value in cases:
            with self.subTest(field=name):
                after = replace(self.after, **{name: value})
                result = compare_retention(replace(self.record, after=after))
                self.assertEqual(result.status, ComparisonStatus.NOT_EVALUABLE)
                self.assertEqual(result.reason_code, "STEP36_CONTEXT_MISMATCH")

    def test_invalid_scores_and_lower_is_better_are_not_evaluable(self) -> None:
        for baseline in ("0", "-1", "NaN", "Infinity"):
            with self.subTest(baseline=baseline):
                before = replace(self.before, value=Decimal(baseline))
                result = compare_retention(replace(self.record, before=before))
                self.assertEqual(result.status, ComparisonStatus.NOT_EVALUABLE)
                self.assertEqual(result.reason_code, "STEP36_INVALID_SCORE")
        for value in ("-1", "NaN", "Infinity"):
            with self.subTest(after=value):
                after = replace(self.after, value=Decimal(value))
                self.assertEqual(
                    compare_retention(replace(self.record, after=after)).status,
                    ComparisonStatus.NOT_EVALUABLE,
                )
        before = replace(self.before, direction=ScoreDirection.LOWER_IS_BETTER)
        after = replace(self.after, direction=ScoreDirection.LOWER_IS_BETTER)
        result = compare_retention(replace(self.record, before=before, after=after))
        self.assertEqual(result.reason_code, "STEP36_DIRECTION_UNSUPPORTED")

    def test_overflow_cannot_look_like_a_valid_comparison(self) -> None:
        huge = Decimal("1e999999999999999999")
        before = replace(self.before, value=huge)
        after = replace(self.after, value=huge)
        with localcontext() as context:
            context.traps[Overflow] = False
            result = compare_retention(replace(self.record, before=before, after=after))
        self.assertEqual(result.status, ComparisonStatus.NOT_EVALUABLE)
        self.assertEqual(result.reason_code, "STEP36_ARITHMETIC_UNAVAILABLE")

    def test_duplicate_reference_and_wrong_time_order_are_not_evaluable(self) -> None:
        duplicate = replace(self.after, reference_id=self.before.reference_id)
        self.assertEqual(
            compare_retention(replace(self.record, after=duplicate)).reason_code,
            "STEP36_DUPLICATE_REFERENCE",
        )
        for timestamp in (self.before.recorded_at_utc, self.before.recorded_at_utc - timedelta(seconds=1)):
            with self.subTest(timestamp=timestamp):
                after = replace(self.after, recorded_at_utc=timestamp)
                self.assertEqual(
                    compare_retention(replace(self.record, after=after)).reason_code,
                    "STEP36_TIME_ORDER_UNKNOWN",
                )

    def test_every_tier_is_unverified_and_original_is_immutable(self) -> None:
        for tier in KnowledgeTier:
            with self.subTest(tier=tier):
                record = replace(self.record, tier=tier)
                self.assertEqual(record.trust, TrustStatus.UNKNOWN)
                self.assertEqual(compare_retention(record).trust, TrustStatus.UNKNOWN)
                self.assertEqual(record.before.value, Decimal("100"))
        with self.assertRaises(FrozenInstanceError):
            self.record.tier = KnowledgeTier.B

    def test_all_operations_are_blocked_even_if_boolean_is_true(self) -> None:
        for operation in Operation:
            for approved in (None, False, True):
                with self.subTest(operation=operation, approved=approved):
                    decision = check_operation(operation, self.record, approved=approved)
                    self.assertEqual(decision.status, GateStatus.BLOCKED)
                    self.assertEqual(decision.reason_code, "STEP36_OPERATION_DISABLED")
        self.assertEqual(
            check_operation(Operation.TRANSFER, None, approved=True).reason_code,
            "STEP36_SKILL_UNKNOWN",
        )
        with self.assertRaises(Step36ContractError):
            check_operation(Operation.APPLY, self.record, approved="yes")

    def test_comparison_and_gate_do_not_access_or_modify_storage(self) -> None:
        with patch("builtins.open", side_effect=AssertionError("unexpected file access")), \
             patch("sqlite3.connect", side_effect=AssertionError("unexpected DB access")), \
             patch("os.remove", side_effect=AssertionError("unexpected deletion")), \
             patch("os.replace", side_effect=AssertionError("unexpected overwrite")):
            result = compare_retention(self.record)
            self.assertEqual(result.trust, TrustStatus.UNKNOWN)
            for operation in Operation:
                self.assertEqual(check_operation(operation, self.record, approved=True).status, GateStatus.BLOCKED)

    def test_invalid_contracts_raise_explicit_errors(self) -> None:
        with self.assertRaises(Step36ContractError):
            replace(self.record, skill_version=True)
        with self.assertRaises(Step36ContractError):
            replace(self.before, value=95.0)
        with self.assertRaises(Step36ContractError):
            replace(self.before, recorded_at_utc=datetime(2026, 1, 1))
        with self.assertRaises(Step36ContractError):
            replace(self.record, tier="A")
        with self.assertRaises(Step36ContractError):
            check_operation("TRANSFER", self.record)


if __name__ == "__main__":
    unittest.main()
