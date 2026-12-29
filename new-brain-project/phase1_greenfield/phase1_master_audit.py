"""
Baby Brain AI — Phase 1 Combined Runtime Audit
Read-only verification. Does not edit source files, open databases,
start servers, launch browsers, install packages, or use network/API.
Run from phase1_greenfield with:
$env:PYTHONPATH="src"; $env:PYTHONDONTWRITEBYTECODE="1"; python .\phase1_master_audit.py
"""

import sys
import unittest
import re
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
UI = ROOT / "ui" / "brain-ui"
sys.path.insert(0, str(SRC))

from baby_brain import event_telemetry as telemetry_module
from baby_brain.contracts import (
    CoreEvent, OperationalStatus, FreshnessStatus, EventCursor,
)
from baby_brain.event_telemetry import InMemoryEventTelemetry
from baby_brain.memory_foundation import (
    MemoryFoundation, MemoryUnavailableError, PersistenceDisabledError,
)

NOW = datetime(2026, 12, 5, 12, 0, tzinfo=timezone.utc)
results = []

def record(name, status, detail=""):
    results.append((name, status, detail))
    print(f"[{status}] {name}" + (f" — {detail}" if detail else ""))

def make_event(event_id, correlation_id, status):
    event_type = {
        OperationalStatus.ACTIVE: "CYCLE_STARTED",
        OperationalStatus.COMPLETED: "CYCLE_COMPLETED",
        OperationalStatus.FAILED: "CYCLE_FAILED",
    }.get(status, "MODULE_UPDATED")
    return CoreEvent(
        event_id=event_id,
        event_type=event_type,
        module_id="coordinator",
        correlation_id=correlation_id,
        occurred_at_utc=NOW,
        status=status,
        reason_code="AUDIT_TEST_FAILURE" if status == OperationalStatus.FAILED else None,
    )

def status_for(snapshot):
    return next(row for row in snapshot.modules if row.module_id == "coordinator")

print("=" * 58)
print("BABY BRAIN AI — PHASE 1 MASTER AUDIT")
print("=" * 58)
print(f"Project: {ROOT}")

# 1. 60-second ACTIVE expiry using a mocked monotonic clock (no 60s wait).
try:
    clock = {"now": 1000.0}
    with patch.object(telemetry_module, "monotonic", side_effect=lambda: clock["now"]):
        telemetry = InMemoryEventTelemetry(capacity=100)
        telemetry.publish(make_event("expiry-active-1", "expiry-cycle-1", OperationalStatus.ACTIVE))
        clock["now"] = 1059.999
        before = telemetry.read_snapshot()
        assert status_for(before).operational_status == OperationalStatus.ACTIVE
        telemetry.read_snapshot()  # Reads must not renew freshness.
        clock["now"] = 1060.0
        after = telemetry.read_snapshot()
        assert status_for(after).operational_status == OperationalStatus.STALE
        assert after.freshness == FreshnessStatus.STALE
    record("60-second ACTIVE expiry", "PASS", "ACTIVE at 59.999s; STALE at 60.000s; reads did not refresh")
except Exception as exc:
    record("60-second ACTIVE expiry", "FAIL", repr(exc))

# 2. 10 incomplete cycles; the 11th must fail closed.
try:
    with patch.object(telemetry_module, "monotonic", return_value=2000.0):
        telemetry = InMemoryEventTelemetry(capacity=100)
        for i in range(10):
            telemetry.publish(make_event(f"limit-active-{i}", f"limit-cycle-{i}", OperationalStatus.ACTIVE))
        seq_before = telemetry.read_snapshot().sequence
        try:
            telemetry.publish(make_event("limit-active-10", "limit-cycle-10", OperationalStatus.ACTIVE))
            raise AssertionError("11th incomplete cycle was unexpectedly accepted")
        except RuntimeError as exc:
            assert "INCOMPLETE_CYCLE_LIMIT_REACHED" in str(exc)
        assert telemetry.read_snapshot().sequence == seq_before == 10
    record("10 incomplete cycle limit", "PASS", "10 accepted; 11th rejected without sequence advance")
except Exception as exc:
    record("10 incomplete cycle limit", "FAIL", repr(exc))

# 3. Recovery: terminal event closes an expired/incomplete cycle and frees a slot.
try:
    clock = {"now": 3000.0}
    with patch.object(telemetry_module, "monotonic", side_effect=lambda: clock["now"]):
        telemetry = InMemoryEventTelemetry(capacity=100)
        for i in range(10):
            telemetry.publish(make_event(f"recover-active-{i}", f"recover-cycle-{i}", OperationalStatus.ACTIVE))
        clock["now"] = 3060.0
        expired = telemetry.read_snapshot()
        assert expired.freshness == FreshnessStatus.STALE
        # Expired-but-unfinished cycles still count toward the 10-cycle cap.
        try:
            telemetry.publish(make_event("recover-active-10-blocked", "recover-cycle-10", OperationalStatus.ACTIVE))
            raise AssertionError("11th cycle was accepted while 10 expired cycles remained unfinished")
        except RuntimeError as exc:
            assert "INCOMPLETE_CYCLE_LIMIT_REACHED" in str(exc)
        # A matching terminal event closes the expired cycle and frees one slot.
        telemetry.publish(make_event("recover-terminal-0", "recover-cycle-0", OperationalStatus.FAILED))
        telemetry.publish(make_event("recover-active-10", "recover-cycle-10", OperationalStatus.ACTIVE))
        snapshot = telemetry.read_snapshot()
        assert snapshot.sequence == 12
        assert status_for(snapshot).operational_status == OperationalStatus.ACTIVE
    record("Expired-cycle recovery", "PASS", "expired unfinished cycles remained counted; matching terminal event freed a slot")
except Exception as exc:
    record("Incomplete-cycle recovery", "FAIL", repr(exc))

# 4. Core/UI boundary: verify declared read-only UI contract; do not claim a live bridge.
try:
    contract_file = UI / "src" / "telemetry" / "contracts.ts"
    reader_file = UI / "src" / "telemetry" / "telemetryReader.ts"
    app_file = UI / "src" / "app.ts"
    for file in (contract_file, reader_file, app_file):
        assert file.is_file(), f"Missing UI source: {file.relative_to(ROOT)}"
    contracts = contract_file.read_text(encoding="utf-8")
    reader = reader_file.read_text(encoding="utf-8")
    app = app_file.read_text(encoding="utf-8")
    assert "ReadOnlyTelemetryReader" in contracts
    assert "readSnapshot" in contracts and "readCapabilities" in contracts and "subscribe" in contracts
    assert "readSnapshot" in reader and "readCapabilities" in reader and "subscribe" in reader
    assert "mountApp" in app
    # The current architecture has no approved/implemented Python↔TypeScript transport bridge.
    record("Core–UI contract boundary", "PASS", "read-only UI contract/source files found and checked")
    record("Live Core–UI integration", "NOT VERIFIED", "no live transport/bridge; no server/browser/build was started")
except Exception as exc:
    record("Core–UI contract boundary", "FAIL", repr(exc))
    record("Live Core–UI integration", "NOT VERIFIED", "contract inspection could not complete")

# Memory safety: no DB open or write; exercise the disabled boundary only.
try:
    memory = MemoryFoundation()
    assert memory.persistence_enabled is False
    assert memory.status().operational_status == OperationalStatus.UNAVAILABLE
    try:
        memory.read_snapshot()
        raise AssertionError("read_snapshot unexpectedly succeeded")
    except MemoryUnavailableError:
        pass
    record("Memory persistence safety", "PASS", "persistence disabled; read unavailable")
except Exception as exc:
    record("Memory persistence safety", "FAIL", repr(exc))

# Existing Phase 1 unit suite.
print("\n" + "=" * 58)
print("EXISTING UNIT TEST SUITE")
print("=" * 58)
try:
    loader = unittest.TestLoader()
    suite = loader.discover(str(ROOT / "tests" / "unit"), pattern="test_*.py", top_level_dir=str(ROOT / "tests" / "unit"))
    count = suite.countTestCases()
    if count == 0:
        raise RuntimeError("No unit tests discovered")
    runner = unittest.TextTestRunner(verbosity=2)
    outcome = runner.run(suite)
    if outcome.wasSuccessful():
        record("Existing unit tests", "PASS", f"{outcome.testsRun}/{count} passed")
    else:
        record("Existing unit tests", "FAIL", f"{len(outcome.failures)} failures; {len(outcome.errors)} errors")
except Exception as exc:
    record("Existing unit tests", "FAIL", repr(exc))

print("\n" + "=" * 58)
print("FINAL MASTER AUDIT REPORT")
print("=" * 58)
for status in ("PASS", "FAIL", "NOT VERIFIED"):
    items = [row for row in results if row[1] == status]
    print(f"{status}: {len(items)}")
    for name, _, detail in items:
        print(f"  - {name}: {detail}")
print("-" * 58)
if any(status == "FAIL" for _, status, _ in results):
    print("VERDICT: REVIEW REQUIRED — one or more checks failed.")
elif any(status == "NOT VERIFIED" for _, status, _ in results):
    print("VERDICT: PARTIAL PASS — no reported failures, but live Core–UI integration remains unverified.")
else:
    print("VERDICT: CHECKS PASSED — this is not automatic Phase 1 acceptance.")
print("Source files were not intentionally modified.")
print("Database was not opened or modified.")
print("=" * 58)
