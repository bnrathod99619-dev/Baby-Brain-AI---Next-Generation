"""Explicitly initialized, local SQLite memory with append-only history."""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import sqlite3
from typing import Iterator, Mapping
from uuid import uuid4

from .contracts import Observation


SCHEMA_VERSION = 1
REQUIRED_TABLES = frozenset(
    {
        "sources",
        "episodes",
        "observations",
        "knowledge_records",
        "knowledge_versions",
        "knowledge_evidence",
        "evidence",
        "hypotheses",
        "verification_records",
        "contradictions",
        "experiment_records",
        "experiment_results",
        "skill_records",
        "skill_versions",
        "adaptations",
        "goals",
        "questions",
        "action_requests",
        "action_decisions",
        "action_feedback",
        "corrections",
        "consolidation_runs",
        "reflection_reports",
        "relations",
        "audit_log",
    }
)

_SCHEMA_SQL = """
CREATE TABLE sources (
    source_id TEXT PRIMARY KEY,
    source_kind TEXT NOT NULL CHECK(length(trim(source_kind)) > 0),
    independence_group TEXT NOT NULL CHECK(length(trim(independence_group)) > 0),
    created_at TEXT NOT NULL
);

CREATE TABLE episodes (
    episode_id TEXT PRIMARY KEY,
    source_id TEXT NOT NULL REFERENCES sources(source_id),
    occurred_at TEXT NOT NULL,
    context_json TEXT NOT NULL
);

CREATE TABLE observations (
    observation_id TEXT PRIMARY KEY,
    episode_id TEXT NOT NULL REFERENCES episodes(episode_id),
    source_id TEXT NOT NULL REFERENCES sources(source_id),
    modality TEXT NOT NULL CHECK(length(trim(modality)) > 0),
    content TEXT NOT NULL CHECK(length(trim(content)) > 0),
    confidence REAL NOT NULL CHECK(confidence >= 0.0 AND confidence <= 1.0),
    context_json TEXT NOT NULL,
    recorded_at TEXT NOT NULL
);

CREATE TABLE hypotheses (
    hypothesis_id TEXT PRIMARY KEY,
    claim TEXT NOT NULL CHECK(length(trim(claim)) > 0),
    context_json TEXT NOT NULL,
    source_id TEXT NOT NULL REFERENCES sources(source_id),
    status TEXT NOT NULL CHECK(status IN (
        'hypothesis', 'under_investigation', 'verified',
        'disproven', 'needs_review'
    )),
    created_at TEXT NOT NULL
);

CREATE TABLE evidence (
    evidence_id TEXT PRIMARY KEY,
    hypothesis_id TEXT NOT NULL REFERENCES hypotheses(hypothesis_id),
    source_id TEXT NOT NULL REFERENCES sources(source_id),
    polarity TEXT NOT NULL CHECK(polarity IN ('supports', 'contradicts', 'neutral')),
    summary TEXT NOT NULL CHECK(length(trim(summary)) > 0),
    created_at TEXT NOT NULL
);

CREATE TABLE verification_records (
    verification_id TEXT PRIMARY KEY,
    hypothesis_id TEXT NOT NULL REFERENCES hypotheses(hypothesis_id),
    outcome TEXT NOT NULL CHECK(outcome IN ('verified', 'disproven', 'inconclusive')),
    supporting_groups INTEGER NOT NULL CHECK(supporting_groups >= 0),
    verifier TEXT NOT NULL CHECK(length(trim(verifier)) > 0),
    rationale TEXT NOT NULL CHECK(length(trim(rationale)) > 0),
    created_at TEXT NOT NULL
);

CREATE TABLE knowledge_records (
    knowledge_id TEXT PRIMARY KEY,
    claim TEXT NOT NULL CHECK(length(trim(claim)) > 0),
    context_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE knowledge_versions (
    knowledge_version_id TEXT PRIMARY KEY,
    knowledge_id TEXT NOT NULL REFERENCES knowledge_records(knowledge_id),
    version_number INTEGER NOT NULL CHECK(version_number > 0),
    hypothesis_id TEXT NOT NULL REFERENCES hypotheses(hypothesis_id),
    verification_id TEXT NOT NULL REFERENCES verification_records(verification_id),
    status TEXT NOT NULL CHECK(status IN (
        'verified_knowledge', 'exception', 'disproven', 'needs_review'
    )),
    created_at TEXT NOT NULL,
    UNIQUE(knowledge_id, version_number)
);

CREATE TABLE knowledge_evidence (
    knowledge_version_id TEXT NOT NULL REFERENCES knowledge_versions(knowledge_version_id),
    evidence_id TEXT NOT NULL REFERENCES evidence(evidence_id),
    PRIMARY KEY (knowledge_version_id, evidence_id)
);

CREATE TABLE contradictions (
    contradiction_id TEXT PRIMARY KEY,
    hypothesis_id TEXT NOT NULL REFERENCES hypotheses(hypothesis_id),
    evidence_id TEXT NOT NULL REFERENCES evidence(evidence_id),
    existing_knowledge_id TEXT REFERENCES knowledge_records(knowledge_id),
    status TEXT NOT NULL CHECK(status IN ('open', 'resolved', 'needs_review')),
    created_at TEXT NOT NULL
);

CREATE TABLE experiment_records (
    experiment_id TEXT PRIMARY KEY,
    hypothesis_id TEXT NOT NULL REFERENCES hypotheses(hypothesis_id),
    safety_status TEXT NOT NULL CHECK(safety_status IN (
        'proposed', 'deferred', 'approved', 'denied', 'sandbox_only'
    )),
    status TEXT NOT NULL CHECK(status IN (
        'proposed', 'not_run', 'completed', 'failed', 'cancelled'
    )),
    plan_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE experiment_results (
    result_id TEXT PRIMARY KEY,
    experiment_id TEXT NOT NULL REFERENCES experiment_records(experiment_id),
    source_id TEXT NOT NULL REFERENCES sources(source_id),
    outcome TEXT NOT NULL,
    result_json TEXT NOT NULL,
    recorded_at TEXT NOT NULL
);

CREATE TABLE skill_records (
    skill_id TEXT PRIMARY KEY,
    name TEXT NOT NULL CHECK(length(trim(name)) > 0),
    context_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE skill_versions (
    skill_version_id TEXT PRIMARY KEY,
    skill_id TEXT NOT NULL REFERENCES skill_records(skill_id),
    version_number INTEGER NOT NULL CHECK(version_number > 0),
    procedure_json TEXT NOT NULL,
    verification_status TEXT NOT NULL CHECK(verification_status IN (
        'proposed', 'under_test', 'verified', 'rejected'
    )),
    created_at TEXT NOT NULL,
    UNIQUE(skill_id, version_number)
);

CREATE TABLE adaptations (
    adaptation_id TEXT PRIMARY KEY,
    skill_version_id TEXT NOT NULL REFERENCES skill_versions(skill_version_id),
    source_body_id TEXT NOT NULL,
    target_body_id TEXT NOT NULL,
    mapping_json TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN (
        'proposed', 'under_test', 'verified', 'rejected'
    )),
    created_at TEXT NOT NULL
);

CREATE TABLE goals (
    goal_id TEXT PRIMARY KEY,
    parent_goal_id TEXT REFERENCES goals(goal_id),
    description TEXT NOT NULL CHECK(length(trim(description)) > 0),
    status TEXT NOT NULL CHECK(status IN (
        'proposed', 'active', 'paused', 'completed', 'rejected'
    )),
    context_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE questions (
    question_id TEXT PRIMARY KEY,
    question TEXT NOT NULL CHECK(length(trim(question)) > 0),
    context_json TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN (
        'open', 'investigating', 'answered', 'deferred'
    )),
    created_at TEXT NOT NULL
);

CREATE TABLE action_requests (
    action_id TEXT PRIMARY KEY,
    action_kind TEXT NOT NULL,
    target TEXT NOT NULL,
    request_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE action_decisions (
    decision_id TEXT PRIMARY KEY,
    action_id TEXT NOT NULL REFERENCES action_requests(action_id),
    outcome TEXT NOT NULL CHECK(outcome IN ('allow', 'deny', 'defer')),
    reason_code TEXT NOT NULL,
    rationale TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE action_feedback (
    feedback_id TEXT PRIMARY KEY,
    action_id TEXT NOT NULL REFERENCES action_requests(action_id),
    source_id TEXT REFERENCES sources(source_id),
    outcome TEXT NOT NULL,
    feedback_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE corrections (
    correction_id TEXT PRIMARY KEY,
    hypothesis_id TEXT NOT NULL REFERENCES hypotheses(hypothesis_id),
    cause TEXT NOT NULL,
    proposal_json TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN (
        'proposed', 'sandbox_test', 'approved', 'rejected', 'rolled_back'
    )),
    created_at TEXT NOT NULL
);

CREATE TABLE consolidation_runs (
    run_id TEXT PRIMARY KEY,
    status TEXT NOT NULL CHECK(status IN ('proposed', 'completed', 'failed')),
    input_snapshot TEXT NOT NULL,
    proposal_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE reflection_reports (
    report_id TEXT PRIMARY KEY,
    cycle_id TEXT,
    metrics_json TEXT NOT NULL,
    findings_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE relations (
    relation_id TEXT PRIMARY KEY,
    subject_kind TEXT NOT NULL,
    subject_id TEXT NOT NULL,
    relation_kind TEXT NOT NULL,
    object_kind TEXT NOT NULL,
    object_id TEXT NOT NULL,
    provenance_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE audit_log (
    audit_id TEXT PRIMARY KEY,
    entity_kind TEXT NOT NULL,
    entity_id TEXT NOT NULL,
    operation TEXT NOT NULL,
    actor TEXT NOT NULL,
    details_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TRIGGER audit_log_no_update
BEFORE UPDATE ON audit_log
BEGIN
    SELECT RAISE(ABORT, 'audit_log is append-only');
END;

CREATE TRIGGER audit_log_no_delete
BEFORE DELETE ON audit_log
BEGIN
    SELECT RAISE(ABORT, 'audit_log is append-only');
END;

CREATE TRIGGER knowledge_versions_no_update
BEFORE UPDATE ON knowledge_versions
BEGIN
    SELECT RAISE(ABORT, 'knowledge_versions are append-only');
END;

CREATE TRIGGER knowledge_versions_no_delete
BEFORE DELETE ON knowledge_versions
BEGIN
    SELECT RAISE(ABORT, 'knowledge_versions are append-only');
END;
"""


@dataclass(frozen=True, slots=True)
class DatabaseValidation:
    valid: bool
    schema_version: int
    integrity_result: str
    errors: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class TextObservationSnapshotRow:
    observation_id: str
    content: str
    source_id: str
    source_kind: str | None
    context_json: str


@dataclass(frozen=True, slots=True)
class TextObservationSnapshot:
    observations: tuple[TextObservationSnapshotRow, ...]
    complete: bool
    input_source_kind: str | None


def _json_value(value: object) -> object:
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("JSON numbers must be finite")
        return value
    if isinstance(value, Mapping):
        result: dict[str, object] = {}
        for key, item in value.items():
            if not isinstance(key, str):
                raise TypeError("JSON object keys must be strings")
            result[key] = _json_value(item)
        return result
    if isinstance(value, (tuple, list)):
        return [_json_value(item) for item in value]
    raise TypeError(f"unsupported JSON value: {type(value).__name__}")


def _json_text(value: object) -> str:
    return json.dumps(
        _json_value(value),
        ensure_ascii=False,
        allow_nan=False,
        sort_keys=True,
        separators=(",", ":"),
    )


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


class SQLiteMemoryStore:
    """Local memory store; constructing it does not create or alter a database."""

    TEXT_SNAPSHOT_LIMIT = 10_000

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path).expanduser().resolve()

    def initialize(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(self.path)
        try:
            connection.execute("PRAGMA foreign_keys = ON")
            version = int(connection.execute("PRAGMA user_version").fetchone()[0])
            if version > SCHEMA_VERSION:
                raise RuntimeError(
                    f"database schema {version} is newer than supported {SCHEMA_VERSION}"
                )
            if version == 0:
                connection.executescript(
                    "BEGIN EXCLUSIVE;\n"
                    + _SCHEMA_SQL
                    + f"\nPRAGMA user_version = {SCHEMA_VERSION};\nCOMMIT;"
                )
            elif version != SCHEMA_VERSION:
                raise RuntimeError(f"no migration path from schema version {version}")
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    @contextmanager
    def _transaction(self) -> Iterator[sqlite3.Connection]:
        if not self.path.is_file():
            raise RuntimeError("database is not initialized; call initialize() explicitly")
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        try:
            connection.execute("PRAGMA foreign_keys = ON")
            version = int(connection.execute("PRAGMA user_version").fetchone()[0])
            if version != SCHEMA_VERSION:
                raise RuntimeError(
                    f"expected schema version {SCHEMA_VERSION}, found {version}"
                )
            connection.execute("BEGIN IMMEDIATE")
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def validate(self) -> DatabaseValidation:
        errors: list[str] = []
        with self._transaction() as connection:
            version = int(connection.execute("PRAGMA user_version").fetchone()[0])
            integrity = str(connection.execute("PRAGMA quick_check").fetchone()[0])
            if integrity != "ok":
                errors.append(f"integrity_check: {integrity}")

            present_tables = {
                row["name"]
                for row in connection.execute(
                    "SELECT name FROM sqlite_master WHERE type = 'table'"
                )
            }
            missing = sorted(REQUIRED_TABLES - present_tables)
            if missing:
                errors.append(f"missing tables: {', '.join(missing)}")

            foreign_key_errors = connection.execute(
                "PRAGMA foreign_key_check"
            ).fetchall()
            if foreign_key_errors:
                errors.append(f"foreign key violations: {len(foreign_key_errors)}")

        return DatabaseValidation(
            valid=not errors and version == SCHEMA_VERSION,
            schema_version=version,
            integrity_result=integrity,
            errors=tuple(errors),
        )

    def read_text_observation_snapshot(
        self, source_id: str
    ) -> TextObservationSnapshot:
        """Read a bounded snapshot without initializing or writing the database."""
        if not source_id.strip():
            raise ValueError("source_id cannot be empty")
        if not self.path.is_file():
            raise RuntimeError("database is not initialized; call initialize() explicitly")
        with self.path.open("rb") as database_file:
            header = database_file.read(100)
        if len(header) < 100 or header[:16] != b"SQLite format 3\x00":
            raise RuntimeError("invalid SQLite database header")
        if header[18] != 1 or header[19] != 1:
            raise RuntimeError("read-only snapshot does not support WAL databases")

        connection = sqlite3.connect(self.path.as_uri() + "?mode=ro", uri=True)
        connection.row_factory = sqlite3.Row
        try:
            connection.execute("PRAGMA query_only = ON")
            connection.execute("BEGIN")
            version = int(connection.execute("PRAGMA user_version").fetchone()[0])
            if version != SCHEMA_VERSION:
                raise RuntimeError(
                    f"expected schema version {SCHEMA_VERSION}, found {version}"
                )
            source = connection.execute(
                "SELECT source_kind FROM sources WHERE source_id = ?", (source_id,)
            ).fetchone()
            rows = connection.execute(
                "SELECT o.observation_id, o.content, o.source_id, "
                "s.source_kind, o.context_json "
                "FROM observations AS o LEFT JOIN sources AS s "
                "ON s.source_id = o.source_id "
                "WHERE o.modality = ? ORDER BY o.observation_id LIMIT ?",
                ("text", self.TEXT_SNAPSHOT_LIMIT + 1),
            ).fetchall()
            return TextObservationSnapshot(
                observations=tuple(
                    TextObservationSnapshotRow(
                        observation_id=row["observation_id"],
                        content=row["content"],
                        source_id=row["source_id"],
                        source_kind=row["source_kind"],
                        context_json=row["context_json"],
                    )
                    for row in rows[: self.TEXT_SNAPSHOT_LIMIT]
                ),
                complete=len(rows) <= self.TEXT_SNAPSHOT_LIMIT,
                input_source_kind=source["source_kind"] if source is not None else None,
            )
        finally:
            connection.close()

    def register_source(
        self,
        source_id: str,
        source_kind: str,
        independence_group: str | None = None,
    ) -> None:
        if not source_id.strip() or not source_kind.strip():
            raise ValueError("source_id and source_kind are required")
        group = independence_group or source_id
        if not group.strip():
            raise ValueError("independence_group cannot be empty")
        with self._transaction() as connection:
            existing = connection.execute(
                "SELECT source_kind, independence_group FROM sources WHERE source_id = ?",
                (source_id,),
            ).fetchone()
            if existing is not None:
                if (
                    existing["source_kind"] != source_kind
                    or existing["independence_group"] != group
                ):
                    raise ValueError("source identity cannot be silently redefined")
                return
            connection.execute(
                "INSERT INTO sources(source_id, source_kind, independence_group, created_at) "
                "VALUES (?, ?, ?, ?)",
                (source_id, source_kind, group, _now()),
            )
            self._append_audit(
                connection,
                "source",
                source_id,
                "created",
                "system",
                {"source_kind": source_kind, "independence_group": group},
            )

    def record_observation(self, observation: Observation) -> str:
        if not isinstance(observation, Observation):
            raise TypeError("record_observation requires an Observation")
        episode_id = str(uuid4())
        recorded_at = _now()
        context_json = _json_text(observation.context)
        with self._transaction() as connection:
            self._ensure_source(
                connection,
                observation.provenance.source_id,
                observation.provenance.source_kind,
            )
            connection.execute(
                "INSERT INTO episodes(episode_id, source_id, occurred_at, context_json) "
                "VALUES (?, ?, ?, ?)",
                (
                    episode_id,
                    observation.provenance.source_id,
                    observation.provenance.captured_at.isoformat(),
                    context_json,
                ),
            )
            connection.execute(
                "INSERT INTO observations("
                "observation_id, episode_id, source_id, modality, content, "
                "confidence, context_json, recorded_at"
                ") VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    observation.observation_id,
                    episode_id,
                    observation.provenance.source_id,
                    observation.modality,
                    observation.content,
                    observation.confidence,
                    context_json,
                    recorded_at,
                ),
            )
            self._append_audit(
                connection,
                "observation",
                observation.observation_id,
                "created",
                "system",
                {"episode_id": episode_id, "source_id": observation.provenance.source_id},
            )
        return episode_id

    def add_hypothesis(
        self,
        hypothesis_id: str,
        claim: str,
        source_id: str,
        context: Mapping[str, object] | None = None,
    ) -> None:
        if not hypothesis_id.strip() or not claim.strip():
            raise ValueError("hypothesis_id and claim are required")
        with self._transaction() as connection:
            connection.execute(
                "INSERT INTO hypotheses("
                "hypothesis_id, claim, context_json, source_id, status, created_at"
                ") VALUES (?, ?, ?, ?, 'under_investigation', ?)",
                (hypothesis_id, claim, _json_text(context or {}), source_id, _now()),
            )
            self._append_audit(
                connection,
                "hypothesis",
                hypothesis_id,
                "created",
                "system",
                {"status": "under_investigation"},
            )

    def add_evidence(
        self,
        evidence_id: str,
        hypothesis_id: str,
        source_id: str,
        summary: str,
        polarity: str = "supports",
    ) -> None:
        if polarity not in {"supports", "contradicts", "neutral"}:
            raise ValueError("polarity must be supports, contradicts, or neutral")
        if not summary.strip():
            raise ValueError("evidence summary cannot be empty")
        with self._transaction() as connection:
            connection.execute(
                "INSERT INTO evidence("
                "evidence_id, hypothesis_id, source_id, polarity, summary, created_at"
                ") VALUES (?, ?, ?, ?, ?, ?)",
                (evidence_id, hypothesis_id, source_id, polarity, summary, _now()),
            )
            self._append_audit(
                connection,
                "evidence",
                evidence_id,
                "created",
                "system",
                {"hypothesis_id": hypothesis_id, "source_id": source_id},
            )

    def record_verification(
        self,
        verification_id: str,
        hypothesis_id: str,
        outcome: str,
        verifier: str,
        rationale: str,
    ) -> int:
        if outcome not in {"verified", "disproven", "inconclusive"}:
            raise ValueError("unsupported verification outcome")
        if not verifier.strip() or not rationale.strip():
            raise ValueError("verifier and rationale are required")
        with self._transaction() as connection:
            rows = connection.execute(
                "SELECT DISTINCT s.independence_group "
                "FROM evidence e JOIN sources s ON s.source_id = e.source_id "
                "WHERE e.hypothesis_id = ? AND e.polarity = 'supports'",
                (hypothesis_id,),
            ).fetchall()
            supporting_groups = len(rows)
            contradictions = int(
                connection.execute(
                    "SELECT COUNT(*) FROM evidence "
                    "WHERE hypothesis_id = ? AND polarity = 'contradicts'",
                    (hypothesis_id,),
                ).fetchone()[0]
            )
            if outcome == "verified" and supporting_groups < 2:
                raise ValueError(
                    "verified knowledge requires supporting evidence from at least "
                    "two distinct independence groups"
                )
            if outcome == "verified" and contradictions:
                raise ValueError(
                    "contradictory evidence must be resolved before verification"
                )
            connection.execute(
                "INSERT INTO verification_records("
                "verification_id, hypothesis_id, outcome, supporting_groups, "
                "verifier, rationale, created_at"
                ") VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    verification_id,
                    hypothesis_id,
                    outcome,
                    supporting_groups,
                    verifier,
                    rationale,
                    _now(),
                ),
            )
            connection.execute(
                "UPDATE hypotheses SET status = ? WHERE hypothesis_id = ?",
                (
                    "verified"
                    if outcome == "verified"
                    else "disproven"
                    if outcome == "disproven"
                    else "needs_review",
                    hypothesis_id,
                ),
            )
            self._append_audit(
                connection,
                "hypothesis",
                hypothesis_id,
                "verification_recorded",
                verifier,
                {
                    "verification_id": verification_id,
                    "outcome": outcome,
                    "supporting_groups": supporting_groups,
                },
            )
        return supporting_groups

    def create_verified_knowledge(
        self,
        knowledge_id: str,
        hypothesis_id: str,
        claim: str,
        context: Mapping[str, object] | None = None,
    ) -> str:
        if not knowledge_id.strip() or not claim.strip():
            raise ValueError("knowledge_id and claim are required")
        knowledge_version_id = str(uuid4())
        with self._transaction() as connection:
            verification = connection.execute(
                "SELECT verification_id, supporting_groups "
                "FROM verification_records "
                "WHERE hypothesis_id = ? AND outcome = 'verified' "
                "ORDER BY created_at DESC LIMIT 1",
                (hypothesis_id,),
            ).fetchone()
            if verification is None or verification["supporting_groups"] < 2:
                raise ValueError(
                    "verified knowledge requires a qualifying verification record"
                )
            connection.execute(
                "INSERT INTO knowledge_records(knowledge_id, claim, context_json, created_at) "
                "VALUES (?, ?, ?, ?)",
                (knowledge_id, claim, _json_text(context or {}), _now()),
            )
            connection.execute(
                "INSERT INTO knowledge_versions("
                "knowledge_version_id, knowledge_id, version_number, hypothesis_id, "
                "verification_id, status, created_at"
                ") VALUES (?, ?, 1, ?, ?, 'verified_knowledge', ?)",
                (
                    knowledge_version_id,
                    knowledge_id,
                    hypothesis_id,
                    verification["verification_id"],
                    _now(),
                ),
            )
            evidence_rows = connection.execute(
                "SELECT evidence_id FROM evidence "
                "WHERE hypothesis_id = ? AND polarity = 'supports'",
                (hypothesis_id,),
            ).fetchall()
            connection.executemany(
                "INSERT INTO knowledge_evidence(knowledge_version_id, evidence_id) "
                "VALUES (?, ?)",
                [
                    (knowledge_version_id, row["evidence_id"])
                    for row in evidence_rows
                ],
            )
            self._append_audit(
                connection,
                "knowledge",
                knowledge_id,
                "version_created",
                "system",
                {
                    "knowledge_version_id": knowledge_version_id,
                    "hypothesis_id": hypothesis_id,
                    "status": "verified_knowledge",
                },
            )
        return knowledge_version_id

    def backup_to(self, destination: str | Path) -> Path:
        target = Path(destination).expanduser().resolve()
        if target == self.path:
            raise ValueError("backup destination must differ from the database")
        if target.exists():
            raise FileExistsError(f"backup destination already exists: {target}")
        if not self.path.is_file():
            raise RuntimeError("database is not initialized")
        target.parent.mkdir(parents=True, exist_ok=True)
        source_connection = sqlite3.connect(self.path)
        target_connection = sqlite3.connect(target)
        try:
            source_connection.backup(target_connection)
        except Exception:
            target_connection.close()
            source_connection.close()
            raise
        else:
            target_connection.close()
            source_connection.close()
        return target

    def _ensure_source(
        self,
        connection: sqlite3.Connection,
        source_id: str,
        source_kind: str,
    ) -> None:
        row = connection.execute(
            "SELECT source_kind FROM sources WHERE source_id = ?",
            (source_id,),
        ).fetchone()
        if row is None:
            connection.execute(
                "INSERT INTO sources(source_id, source_kind, independence_group, created_at) "
                "VALUES (?, ?, ?, ?)",
                (source_id, source_kind, source_id, _now()),
            )
        elif row["source_kind"] != source_kind:
            raise ValueError("source identity cannot be silently redefined")

    def _append_audit(
        self,
        connection: sqlite3.Connection,
        entity_kind: str,
        entity_id: str,
        operation: str,
        actor: str,
        details: Mapping[str, object],
    ) -> None:
        connection.execute(
            "INSERT INTO audit_log("
            "audit_id, entity_kind, entity_id, operation, actor, details_json, created_at"
            ") VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                str(uuid4()),
                entity_kind,
                entity_id,
                operation,
                actor,
                _json_text(details),
                _now(),
            ),
        )
