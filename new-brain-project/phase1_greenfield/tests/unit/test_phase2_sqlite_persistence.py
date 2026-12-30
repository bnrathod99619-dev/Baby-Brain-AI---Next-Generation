import os
from pathlib import Path
import tempfile
import unittest

from baby_brain.contracts import (
    FreshnessStatus,
    InputEnvelope,
    Observation,
    SourceProvenance,
    utc_now,
)
from baby_brain.memory_foundation import MemoryFoundation
from baby_brain.perception import Perception
from baby_brain.coordinator import CycleResult
from baby_brain.contracts import OperationalStatus
from baby_brain.phase2_adapter import Phase2Adapter, Phase2AdapterError
from baby_brain.phase2_foundation import (
    MAX_NEW_OBSERVATIONS,
    MAX_EXISTING_MEMORY_OBSERVATIONS,
    Phase2ContextAssembler,
    Phase2Coordinator,
    Phase2CycleRequest,
    Phase2MemorySnapshot,
    Phase2Status,
    SnapshotRevisionProof,
)
from baby_brain.sqlite_test_memory import (
    IsolatedSQLiteMemoryStore,
    IsolatedSQLiteWorkspace,
    SQLiteMemoryContractError,
    SQLiteMemorySafetyError,
    SnapshotConsistencyError,
)


class Phase2IsolatedSQLitePersistenceTests(unittest.TestCase):
    @staticmethod
    def _phase1_result(observation: Observation, cycle_id: str) -> CycleResult:
        return CycleResult(
            cycle_id=cycle_id,
            input_id=observation.input_id,
            status=OperationalStatus.COMPLETED,
            perception_status=OperationalStatus.COMPLETED,
            attention_status=OperationalStatus.UNKNOWN,
            memory_status=OperationalStatus.UNAVAILABLE,
            observation=observation,
            attention=None,
            events=(),
            errors=(),
        )

    @staticmethod
    def _envelope(input_id: str, text: str) -> InputEnvelope:
        now = utc_now()
        return InputEnvelope(
            input_id=input_id,
            text=text,
            received_at_utc=now,
            source=SourceProvenance(
                source_id="src-" + input_id,
                producer="phase2-sqlite-test",
                acquisition_method="unit_test",
                acquired_at_utc=now,
            ),
        )

    @staticmethod
    def _observation(
        observation_id: str,
        *,
        input_id: str = "input-1",
        original_text: str = "sample",
        uncertainty=None,
    ) -> Observation:
        now = utc_now()
        return Observation(
            observation_id=observation_id,
            input_id=input_id,
            original_text=original_text,
            normalized_text=original_text,
            modality="text",
            quality_status="RAW",
            uncertainty=uncertainty,
            source=SourceProvenance(
                source_id="src-" + observation_id,
                producer="phase2-sqlite-test",
                acquisition_method="unit_test",
                acquired_at_utc=now,
            ),
            context_ref=None,
            created_at_utc=now,
        )

    def test_phase1_memory_foundation_remains_disabled(self) -> None:
        memory = MemoryFoundation()
        self.assertFalse(memory.persistence_enabled)

    def test_refuses_production_db_path_for_open_and_backup(self) -> None:
        with tempfile.TemporaryDirectory() as external, IsolatedSQLiteWorkspace() as workspace:
            forbidden = Path(external) / "production.db"
            forbidden.write_bytes(b"untouched")
            with self.assertRaises(SQLiteMemorySafetyError):
                IsolatedSQLiteMemoryStore(workspace, forbidden)
            with self.assertRaises(SQLiteMemorySafetyError):
                workspace.create_database("5_hippocampus_memory.db")
            with self.assertRaises(SQLiteMemorySafetyError):
                workspace.create_database("..\\production.db")

            valid = workspace.create_database("isolated_test.db")
            with IsolatedSQLiteMemoryStore(workspace, valid) as store:
                store.initialize()
                with self.assertRaises(SQLiteMemorySafetyError):
                    store.backup_to(forbidden)
            self.assertEqual(forbidden.read_bytes(), b"untouched")

    def test_workspace_rejects_replaced_and_hard_linked_files(self) -> None:
        with IsolatedSQLiteWorkspace() as workspace:
            db_path = workspace.create_database("guard-test.db")
            alias = db_path.with_name("guard-alias.db")
            os.link(db_path, alias)
            with self.assertRaises(SQLiteMemorySafetyError):
                IsolatedSQLiteMemoryStore(workspace, db_path)
            alias.unlink()
            db_path.unlink()
            db_path.write_bytes(b"replacement")
            with self.assertRaises(SQLiteMemorySafetyError):
                IsolatedSQLiteMemoryStore(workspace, db_path)

    def test_workspace_cleanup_removes_test_files(self) -> None:
        with IsolatedSQLiteWorkspace() as workspace:
            db_path = workspace.create_database("cleanup-test.db")
            with IsolatedSQLiteMemoryStore(workspace, db_path) as store:
                store.initialize()
            self.assertTrue(db_path.exists())
        self.assertFalse(db_path.exists())
        with self.assertRaises(SQLiteMemorySafetyError):
            IsolatedSQLiteMemoryStore(workspace, db_path)

    def test_end_to_end_envelope_to_sqlite_snapshot_to_phase2_cycle(self) -> None:
        with IsolatedSQLiteWorkspace() as workspace:
            db_path = workspace.create_database("cycle_test.db")
            perception = Perception()

            past_envelope = self._envelope("env-past-1", "Rain makes ground wet")
            past_result = perception.process(past_envelope, "corr-past-1")
            self.assertIsNotNone(past_result.observation)

            with IsolatedSQLiteMemoryStore(workspace, db_path) as store:
                store.initialize()
                rev1 = store.record_experience(past_result.observation)
                self.assertEqual(rev1, 1)

            # Reopen the temp file to verify real disk persistence.
            with IsolatedSQLiteMemoryStore(workspace, db_path) as reopened:
                self.assertEqual(reopened.current_revision(), 1)
                current_envelope = self._envelope("env-now-1", "What about roof?")
                current_result = perception.process(current_envelope, "corr-now-1")
                self.assertIsNotNone(current_result.observation)

                request = Phase2Adapter.create_request(
                    self._phase1_result(current_result.observation, "cycle-sqlite-1")
                )
                snapshot = reopened.create_cycle_snapshot("cycle-sqlite-1")

                self.assertEqual(snapshot.correlation_id, "cycle-sqlite-1")
                self.assertIsNotNone(snapshot.revision_proof)
                self.assertTrue(snapshot.revision_proof.is_consistent)
                self.assertEqual(snapshot.revision_proof.start_revision, 1)
                self.assertEqual(snapshot.revision_proof.pinned_revision, 1)
                self.assertEqual(snapshot.revision_proof.end_revision, 1)
                self.assertEqual(snapshot.revision_proof.authoritative_count, 1)

                coordinator = Phase2Coordinator(
                    context_assembler=Phase2ContextAssembler(
                        require_revision_proof=True
                    )
                )
                result = coordinator.run_cycle(request, snapshot)

                self.assertEqual(result.status, Phase2Status.PROPOSALS_READY)
                self.assertIsNotNone(result.context)
                self.assertEqual(
                    result.context.request_observation_ids,
                    (current_result.observation.observation_id,),
                )
                self.assertEqual(
                    result.context.snapshot_observation_ids,
                    (past_result.observation.observation_id,),
                )
                self.assertEqual(
                    result.context.snapshot_revision_proof, snapshot.revision_proof
                )

    def test_adapter_rejects_mismatched_observation_input_id(self) -> None:
        wrong_obs = self._observation("obs-1", input_id="env-B")
        cycle = self._phase1_result(wrong_obs, "cycle-1")
        cycle = CycleResult(
            cycle_id=cycle.cycle_id,
            input_id="env-A",
            status=cycle.status,
            perception_status=cycle.perception_status,
            attention_status=cycle.attention_status,
            memory_status=cycle.memory_status,
            observation=cycle.observation,
            attention=cycle.attention,
            events=cycle.events,
            errors=cycle.errors,
        )
        with self.assertRaises(Phase2AdapterError):
            Phase2Adapter.create_request(cycle)

    def test_zero_deletion_archive_and_versioned_knowledge_lineage(self) -> None:
        with IsolatedSQLiteWorkspace() as workspace:
            db_path = workspace.create_database("lineage_test.db")
            obs = self._observation("obs-magnet-1", original_text="magnet pulls iron")

            with IsolatedSQLiteMemoryStore(workspace, db_path) as store:
                store.initialize()
                store.record_experience(obs)
                v1 = store.append_knowledge_version(
                    "rule-magnet",
                    "All metals stick to magnets",
                    status="PROPOSAL",
                    source_observation_id=obs.observation_id,
                )
                v2 = store.append_knowledge_version(
                    "rule-magnet",
                    "Iron sticks to magnets; copper does not",
                    status="REVISED_PROPOSAL",
                    source_observation_id=obs.observation_id,
                )
                store.archive_experience(obs.observation_id, "superseded_by_retest")

                # Raw experience row must still exist (Zero Deletion).
                raw_row = store.get_experience_row(obs.observation_id)
                self.assertIsNotNone(raw_row)
                self.assertEqual(raw_row["archived"], 1)
                self.assertEqual(raw_row["original_text"], "magnet pulls iron")

                # Active snapshot excludes archived row and stays consistent.
                active_snap = store.create_cycle_snapshot("cycle-active")
                self.assertEqual(len(active_snap.observations), 0)
                self.assertEqual(active_snap.revision_proof.authoritative_count, 0)

                # Archived-inclusive snapshot still recovers the raw row.
                all_snap = store.create_cycle_snapshot(
                    "cycle-all", include_archived=True
                )
                self.assertEqual(len(all_snap.observations), 1)
                self.assertEqual(all_snap.revision_proof.authoritative_count, 1)

                # Both v1 and v2 knowledge versions persist intact.
                history = store.get_knowledge_history("rule-magnet")
                self.assertEqual(len(history), 2)
                self.assertEqual(history[0].version, v1.version)
                self.assertEqual(history[0].superseded_by_version, v2.version)
                self.assertEqual(history[0].statement, "All metals stick to magnets")
                self.assertEqual(history[1].version, v2.version)
                self.assertEqual(history[1].parent_version, v1.version)
                self.assertIsNone(history[1].superseded_by_version)

                # Duplicate experience write is rejected cleanly.
                with self.assertRaises(SQLiteMemoryContractError):
                    store.record_experience(obs)

    def test_revision_drift_cycle_mismatch_and_count_mismatch_fail_closed(self) -> None:
        with IsolatedSQLiteWorkspace() as workspace:
            db_path = workspace.create_database("consistency_test.db")
            obs = self._observation("obs-1")

            with IsolatedSQLiteMemoryStore(workspace, db_path) as store:
                store.initialize()
                store.record_experience(obs)

                with self.assertRaises(SnapshotConsistencyError) as ctx:
                    store.create_cycle_snapshot(
                        "cycle-drift", _simulate_end_revision_drift=1
                    )
                self.assertEqual(
                    ctx.exception.reason_code, "PHASE2_SNAPSHOT_REVISION_MISMATCH"
                )

                good_snap = store.create_cycle_snapshot("cycle-A")
                request_b = Phase2CycleRequest(
                    correlation_id="cycle-B",
                    requested_at_utc=utc_now(),
                    observations=(),
                )
                strict_coord = Phase2Coordinator(
                    context_assembler=Phase2ContextAssembler(
                        require_revision_proof=True
                    )
                )
                cycle_mismatch = strict_coord.run_cycle(request_b, good_snap)
                self.assertEqual(cycle_mismatch.status, Phase2Status.BLOCKED)
                self.assertEqual(
                    cycle_mismatch.reason_code, "PHASE2_SNAPSHOT_CYCLE_MISMATCH"
                )

                bad_count_snap = Phase2MemorySnapshot(
                    snapshot_id="snap-bad-count",
                    source_revision="revision-1",
                    captured_at_utc=utc_now(),
                    freshness=FreshnessStatus.FRESH,
                    complete=True,
                    observations=(obs,),
                    correlation_id="cycle-B",
                    revision_proof=SnapshotRevisionProof(
                        start_revision=1,
                        pinned_revision=1,
                        end_revision=1,
                        authoritative_count=2,
                        scope_label="active_experiences",
                    ),
                )
                count_mismatch = strict_coord.run_cycle(request_b, bad_count_snap)
                self.assertEqual(count_mismatch.status, Phase2Status.BLOCKED)
                self.assertEqual(
                    count_mismatch.reason_code, "PHASE2_SNAPSHOT_COUNT_MISMATCH"
                )

                missing_proof_snap = Phase2MemorySnapshot(
                    snapshot_id="snap-no-proof",
                    source_revision="revision-1",
                    captured_at_utc=utc_now(),
                    freshness=FreshnessStatus.FRESH,
                    complete=True,
                    observations=(obs,),
                )
                missing_proof = strict_coord.run_cycle(request_b, missing_proof_snap)
                self.assertEqual(missing_proof.status, Phase2Status.BLOCKED)
                self.assertEqual(
                    missing_proof.reason_code, "PHASE2_SNAPSHOT_CYCLE_ID_REQUIRED"
                )
                missing_revision = Phase2MemorySnapshot(
                    snapshot_id="snap-no-revision",
                    source_revision="revision-1",
                    captured_at_utc=utc_now(),
                    freshness=FreshnessStatus.FRESH,
                    complete=True,
                    observations=(obs,),
                    correlation_id="cycle-B",
                )
                missing_revision_result = strict_coord.run_cycle(
                    request_b, missing_revision
                )
                self.assertEqual(missing_revision_result.status, Phase2Status.BLOCKED)
                self.assertEqual(
                    missing_revision_result.reason_code,
                    "PHASE2_SNAPSHOT_REVISION_PROOF_REQUIRED",
                )
                wrong_revision = Phase2MemorySnapshot(
                    snapshot_id="snap-wrong-revision",
                    source_revision="revision-2",
                    captured_at_utc=utc_now(),
                    freshness=FreshnessStatus.FRESH,
                    complete=True,
                    observations=(obs,),
                    correlation_id="cycle-B",
                    revision_proof=SnapshotRevisionProof(
                        start_revision=1,
                        pinned_revision=1,
                        end_revision=1,
                        authoritative_count=1,
                        scope_label="active_experiences",
                    ),
                )
                wrong_revision_result = strict_coord.run_cycle(
                    request_b, wrong_revision
                )
                self.assertEqual(wrong_revision_result.status, Phase2Status.BLOCKED)
                self.assertEqual(
                    wrong_revision_result.reason_code,
                    "PHASE2_SNAPSHOT_REVISION_MISMATCH",
                )

    def test_concurrent_commit_during_snapshot_is_detected(self) -> None:
        with IsolatedSQLiteWorkspace() as workspace:
            db_path = workspace.create_database("concurrent-test.db")
            with IsolatedSQLiteMemoryStore(workspace, db_path) as reader:
                reader.initialize()
                reader.record_experience(self._observation("original"))
                with IsolatedSQLiteMemoryStore(workspace, db_path) as writer:
                    changed = []

                    def commit_during_read(statement: str) -> None:
                        if "SELECT COUNT(*)" in statement and not changed:
                            writer.record_experience(self._observation("concurrent"))
                            changed.append(True)

                    reader._conn.set_trace_callback(commit_during_read)
                    with self.assertRaises(SnapshotConsistencyError) as caught:
                        reader.create_cycle_snapshot("cycle-concurrent")
                    reader._conn.set_trace_callback(None)
                    self.assertTrue(changed)
                    self.assertEqual(
                        caught.exception.reason_code,
                        "PHASE2_SNAPSHOT_REVISION_MISMATCH",
                    )

    def test_independent_twenty_plus_twenty_with_real_sqlite_snapshot(self) -> None:
        with IsolatedSQLiteWorkspace() as workspace:
            db_path = workspace.create_database("twenty_twenty.db")
            with IsolatedSQLiteMemoryStore(workspace, db_path) as store:
                store.initialize()
                for idx in range(MAX_EXISTING_MEMORY_OBSERVATIONS):
                    store.record_experience(
                        self._observation(
                            "snap-obs-{}".format(idx),
                            input_id="snap-in-{}".format(idx),
                            original_text="past {}".format(idx),
                        )
                    )
                snapshot = store.create_cycle_snapshot("cycle-40")
                request = Phase2CycleRequest(
                    correlation_id="cycle-40",
                    requested_at_utc=utc_now(),
                    observations=tuple(
                        self._observation(
                            "req-obs-{}".format(idx),
                            input_id="req-in-{}".format(idx),
                            original_text="new {}".format(idx),
                        )
                        for idx in range(MAX_NEW_OBSERVATIONS)
                    ),
                )
                result = Phase2Coordinator(
                    context_assembler=Phase2ContextAssembler(
                        require_revision_proof=True
                    )
                ).run_cycle(request, snapshot)

                self.assertEqual(result.status, Phase2Status.PROPOSALS_READY)
                self.assertEqual(
                    len(result.context.request_observation_ids)
                    + len(result.context.snapshot_observation_ids),
                    40,
                )

                # Adding a 21st record must cause snapshot completeness to report False.
                store.record_experience(
                    self._observation(
                        "snap-obs-20",
                        input_id="snap-in-20",
                        original_text="overflow record",
                    )
                )
                truncated_snap = store.create_cycle_snapshot("cycle-41")
                self.assertFalse(truncated_snap.complete)
                blocked = Phase2Coordinator(
                    context_assembler=Phase2ContextAssembler(
                        require_revision_proof=True
                    )
                ).run_cycle(
                    Phase2CycleRequest(
                        correlation_id="cycle-41",
                        requested_at_utc=utc_now(),
                        observations=(),
                    ),
                    truncated_snap,
                )
                self.assertEqual(blocked.status, Phase2Status.BLOCKED)
                self.assertEqual(blocked.reason_code, "PHASE2_SNAPSHOT_INCOMPLETE")

    def test_online_backup_and_restore_preserve_revision_and_rows(self) -> None:
        with IsolatedSQLiteWorkspace() as workspace:
            src_path = workspace.create_database("source.db")
            bak_path = workspace.create_database("backup.db")
            obs = self._observation("obs-bak-1", original_text="preserved")

            with IsolatedSQLiteMemoryStore(workspace, src_path) as store:
                store.initialize()
                store.record_experience(obs)
                store.append_knowledge_version("rule-bak", "v1 rule")
                original_rev = store.current_revision()
                store.backup_to(bak_path)

            with IsolatedSQLiteMemoryStore(workspace, bak_path) as restored:
                self.assertEqual(restored.current_revision(), original_rev)
                row = restored.get_experience_row("obs-bak-1")
                self.assertIsNotNone(row)
                self.assertEqual(row["original_text"], "preserved")
                self.assertEqual(len(restored.get_knowledge_history("rule-bak")), 1)


if __name__ == "__main__":
    unittest.main()
