"""Isolated test-only SQLite Memory store and Snapshot proof provider.

This module is separated from Phase 1 ``MemoryFoundation`` and only opens
files created inside its own temporary workspace.

Design guarantees:
- Test files are exclusively created in a managed temporary workspace.
- Separate append-only ``experiences`` and versioned ``knowledge_versions``.
- Zero Deletion: no DELETE API; archiving preserves raw rows.
- Atomic monotonic revision counter inside every committed write transaction.
- Single read-transaction ``create_cycle_snapshot()`` proving
  ``R_start == R_pinned == R_end`` and scoped authoritative row count.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
import os
from pathlib import Path
import sqlite3
import tempfile
from typing import Dict, Optional, Tuple, Union

from .contracts import FreshnessStatus, Observation, SourceProvenance, new_id, utc_now
from .phase2_foundation import (
    MAX_EXISTING_MEMORY_OBSERVATIONS,
    Phase2MemorySnapshot,
    SnapshotRevisionProof,
)


SCHEMA_VERSION = 1


class SQLiteMemorySafetyError(ValueError):
    """Raised when a caller attempts to touch a forbidden database path."""


class SQLiteMemoryContractError(ValueError):
    """Raised when a write or query violates the isolated memory contract."""


class SnapshotConsistencyError(RuntimeError):
    """Raised when a snapshot fails R_start == R_pinned == R_end verification."""

    def __init__(self, reason_code: str, message: str = "") -> None:
        self.reason_code = reason_code
        super().__init__(message or reason_code)


@dataclass(frozen=True)
class KnowledgeVersionRecord:
    entry_id: str
    version: int
    statement: str
    status: str
    parent_version: Optional[int]
    source_observation_id: Optional[str]
    recorded_revision: int
    created_at_utc: datetime
    superseded_by_version: Optional[int]


class IsolatedSQLiteWorkspace:
    """Own disposable files; no caller-supplied directory or existing DB is allowed."""

    def __init__(self) -> None:
        self._temporary_directory = tempfile.TemporaryDirectory(
            prefix="baby-brain-sqlite-test-"
        )
        self._root = Path(self._temporary_directory.name).resolve(strict=True)
        self._files: Dict[Path, Tuple[int, int]] = {}
        self._closed = False

    def create_database(self, name: str) -> Path:
        if self._closed:
            raise SQLiteMemorySafetyError("Temporary workspace is closed")
        if (
            not isinstance(name, str)
            or not name
            or name in (".", "..")
            or Path(name).name != name
            or "/" in name
            or "\\" in name
            or ":" in name
            or "5_hippocampus_memory" in name.lower()
        ):
            raise SQLiteMemorySafetyError("Only simple test database names are allowed")
        path = self._root / name
        flags = os.O_CREAT | os.O_EXCL | os.O_WRONLY
        flags |= getattr(os, "O_NOFOLLOW", 0)
        fd = os.open(str(path), flags, 0o600)
        try:
            info = os.fstat(fd)
            self._files[path] = (info.st_dev, info.st_ino)
        finally:
            os.close(fd)
        return path

    def validate_database(self, db_path: Union[str, Path]) -> Path:
        if self._closed or not isinstance(db_path, (str, Path)):
            raise SQLiteMemorySafetyError("An active test workspace is required")
        path = Path(db_path)
        if path not in self._files:
            raise SQLiteMemorySafetyError("Database is not owned by this test workspace")
        if path.is_symlink() or path.resolve(strict=True) != path:
            raise SQLiteMemorySafetyError("Database links are not allowed")
        info = path.stat()
        if (info.st_dev, info.st_ino) != self._files[path] or info.st_nlink != 1:
            raise SQLiteMemorySafetyError("Database identity changed or has hard links")
        return path

    def __enter__(self) -> "IsolatedSQLiteWorkspace":
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self._closed = True
        self._temporary_directory.cleanup()


def _require_nonempty_text(value: str, field_name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise SQLiteMemoryContractError(
            "{} must be a non-empty string".format(field_name)
        )
    return value


def _parse_utc(iso_value: str) -> datetime:
    parsed = datetime.fromisoformat(iso_value)
    return parsed


class IsolatedSQLiteMemoryStore:
    """Explicit-path isolated SQLite store for Phase 1-2 verification tests."""

    def __init__(
        self, workspace: IsolatedSQLiteWorkspace, db_path: Union[str, Path]
    ) -> None:
        if not isinstance(workspace, IsolatedSQLiteWorkspace):
            raise SQLiteMemorySafetyError("An isolated test workspace is required")
        self._workspace = workspace
        self._db_path = str(workspace.validate_database(db_path))
        # isolation_level=None gives explicit BEGIN / COMMIT / ROLLBACK control.
        self._conn = sqlite3.connect(self._db_path, isolation_level=None, timeout=5.0)
        self._conn.row_factory = sqlite3.Row
        self._closed = False
        self._configure_connection()

    @property
    def db_path(self) -> str:
        return self._db_path

    @property
    def closed(self) -> bool:
        return self._closed

    def _configure_connection(self) -> None:
        self._conn.execute("PRAGMA foreign_keys = ON;")
        self._conn.execute("PRAGMA busy_timeout = 5000;")
        self._conn.execute("PRAGMA journal_mode = WAL;")

    def _ensure_open(self) -> None:
        if self._closed:
            raise SQLiteMemoryContractError("SQLite store is closed")

    def initialize(self) -> None:
        """Create schema tables and metadata rows idempotently."""
        self._ensure_open()
        self._conn.execute("BEGIN IMMEDIATE;")
        try:
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS memory_meta (
                    key TEXT PRIMARY KEY,
                    value INTEGER NOT NULL
                );
                """
            )
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS experiences (
                    observation_id TEXT PRIMARY KEY,
                    input_id TEXT NOT NULL,
                    original_text TEXT NOT NULL,
                    normalized_text TEXT NOT NULL,
                    modality TEXT NOT NULL,
                    quality_status TEXT NOT NULL,
                    uncertainty TEXT,
                    source_id TEXT NOT NULL,
                    producer TEXT NOT NULL,
                    acquisition_method TEXT NOT NULL,
                    acquired_at_utc TEXT NOT NULL,
                    body_id TEXT,
                    body_provenance_status TEXT NOT NULL,
                    context_ref TEXT,
                    created_at_utc TEXT NOT NULL,
                    recorded_revision INTEGER NOT NULL CHECK (recorded_revision >= 1),
                    archived INTEGER NOT NULL DEFAULT 0 CHECK (archived IN (0, 1)),
                    archived_reason TEXT
                );
                """
            )
            self._conn.execute(
                """
                CREATE INDEX IF NOT EXISTS idx_experiences_active_order
                ON experiences (archived, recorded_revision DESC, created_at_utc DESC, observation_id ASC);
                """
            )
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS knowledge_versions (
                    entry_id TEXT NOT NULL,
                    version INTEGER NOT NULL CHECK (version >= 1),
                    statement TEXT NOT NULL,
                    status TEXT NOT NULL,
                    parent_version INTEGER,
                    source_observation_id TEXT,
                    recorded_revision INTEGER NOT NULL CHECK (recorded_revision >= 1),
                    created_at_utc TEXT NOT NULL,
                    superseded_by_version INTEGER,
                    PRIMARY KEY (entry_id, version),
                    FOREIGN KEY (source_observation_id) REFERENCES experiences(observation_id)
                );
                """
            )
            self._conn.execute(
                "INSERT OR IGNORE INTO memory_meta (key, value) VALUES ('schema_version', ?);",
                (SCHEMA_VERSION,),
            )
            self._conn.execute(
                "INSERT OR IGNORE INTO memory_meta (key, value) VALUES ('revision', 0);"
            )
            self._conn.execute("COMMIT;")
        except Exception:
            self._conn.execute("ROLLBACK;")
            raise

    def close(self) -> None:
        if not self._closed:
            self._conn.close()
            self._closed = True

    def __enter__(self) -> "IsolatedSQLiteMemoryStore":
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()

    def _bump_revision_in_tx(self) -> int:
        row = self._conn.execute(
            "SELECT value FROM memory_meta WHERE key = 'revision';"
        ).fetchone()
        if row is None:
            raise SQLiteMemoryContractError("memory_meta revision row missing")
        next_revision = int(row["value"]) + 1
        self._conn.execute(
            "UPDATE memory_meta SET value = ? WHERE key = 'revision';",
            (next_revision,),
        )
        return next_revision

    def current_revision(self) -> int:
        self._ensure_open()
        row = self._conn.execute(
            "SELECT value FROM memory_meta WHERE key = 'revision';"
        ).fetchone()
        if row is None:
            raise SQLiteMemoryContractError("Store is not initialized")
        return int(row["value"])

    def record_experience(self, observation: Observation) -> int:
        """Append one raw Observation inside an atomic transaction."""
        self._ensure_open()
        if not isinstance(observation, Observation):
            raise SQLiteMemoryContractError("observation must be an Observation")
        self._conn.execute("BEGIN IMMEDIATE;")
        try:
            revision = self._bump_revision_in_tx()
            self._conn.execute(
                """
                INSERT INTO experiences (
                    observation_id,
                    input_id,
                    original_text,
                    normalized_text,
                    modality,
                    quality_status,
                    uncertainty,
                    source_id,
                    producer,
                    acquisition_method,
                    acquired_at_utc,
                    body_id,
                    body_provenance_status,
                    context_ref,
                    created_at_utc,
                    recorded_revision,
                    archived,
                    archived_reason
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, NULL);
                """,
                (
                    observation.observation_id,
                    observation.input_id,
                    observation.original_text,
                    observation.normalized_text,
                    observation.modality,
                    observation.quality_status,
                    observation.uncertainty,
                    observation.source.source_id,
                    observation.source.producer,
                    observation.source.acquisition_method,
                    observation.source.acquired_at_utc.isoformat(),
                    observation.source.body_id,
                    observation.source.body_provenance_status,
                    observation.context_ref,
                    observation.created_at_utc.isoformat(),
                    revision,
                ),
            )
            self._conn.execute("COMMIT;")
            return revision
        except sqlite3.IntegrityError as error:
            self._conn.execute("ROLLBACK;")
            raise SQLiteMemoryContractError(
                "Duplicate or invalid experience observation: {}".format(
                    observation.observation_id
                )
            ) from error
        except Exception:
            self._conn.execute("ROLLBACK;")
            raise

    def archive_experience(self, observation_id: str, reason: str) -> int:
        """Zero-Deletion archive: marks row archived without deleting raw data."""
        self._ensure_open()
        _require_nonempty_text(observation_id, "observation_id")
        _require_nonempty_text(reason, "reason")
        self._conn.execute("BEGIN IMMEDIATE;")
        try:
            existing = self._conn.execute(
                "SELECT observation_id, archived FROM experiences WHERE observation_id = ?;",
                (observation_id,),
            ).fetchone()
            if existing is None:
                raise SQLiteMemoryContractError(
                    "Experience not found: {}".format(observation_id)
                )
            if int(existing["archived"]) == 1:
                raise SQLiteMemoryContractError(
                    "Experience already archived: {}".format(observation_id)
                )
            revision = self._bump_revision_in_tx()
            self._conn.execute(
                "UPDATE experiences SET archived = 1, archived_reason = ? WHERE observation_id = ?;",
                (reason.strip(), observation_id),
            )
            self._conn.execute("COMMIT;")
            return revision
        except Exception:
            self._conn.execute("ROLLBACK;")
            raise

    def get_experience_row(self, observation_id: str) -> Optional[Dict[str, object]]:
        self._ensure_open()
        _require_nonempty_text(observation_id, "observation_id")
        row = self._conn.execute(
            "SELECT * FROM experiences WHERE observation_id = ?;",
            (observation_id,),
        ).fetchone()
        return dict(row) if row is not None else None

    def append_knowledge_version(
        self,
        entry_id: str,
        statement: str,
        *,
        status: str = "PROPOSAL",
        source_observation_id: Optional[str] = None,
    ) -> KnowledgeVersionRecord:
        """Append v1 -> v2 knowledge version without overwriting prior statements."""
        self._ensure_open()
        _require_nonempty_text(entry_id, "entry_id")
        _require_nonempty_text(statement, "statement")
        _require_nonempty_text(status, "status")
        if source_observation_id is not None:
            _require_nonempty_text(source_observation_id, "source_observation_id")

        now = utc_now()
        self._conn.execute("BEGIN IMMEDIATE;")
        try:
            latest = self._conn.execute(
                """
                SELECT version FROM knowledge_versions
                WHERE entry_id = ?
                ORDER BY version DESC
                LIMIT 1;
                """,
                (entry_id,),
            ).fetchone()
            parent_version = int(latest["version"]) if latest is not None else None
            next_version = (parent_version or 0) + 1
            revision = self._bump_revision_in_tx()
            if parent_version is not None:
                self._conn.execute(
                    """
                    UPDATE knowledge_versions
                    SET superseded_by_version = ?
                    WHERE entry_id = ? AND version = ?;
                    """,
                    (next_version, entry_id, parent_version),
                )
            self._conn.execute(
                """
                INSERT INTO knowledge_versions (
                    entry_id,
                    version,
                    statement,
                    status,
                    parent_version,
                    source_observation_id,
                    recorded_revision,
                    created_at_utc,
                    superseded_by_version
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, NULL);
                """,
                (
                    entry_id,
                    next_version,
                    statement.strip(),
                    status.strip(),
                    parent_version,
                    source_observation_id,
                    revision,
                    now.isoformat(),
                ),
            )
            self._conn.execute("COMMIT;")
            return KnowledgeVersionRecord(
                entry_id=entry_id,
                version=next_version,
                statement=statement.strip(),
                status=status.strip(),
                parent_version=parent_version,
                source_observation_id=source_observation_id,
                recorded_revision=revision,
                created_at_utc=now,
                superseded_by_version=None,
            )
        except sqlite3.IntegrityError as error:
            self._conn.execute("ROLLBACK;")
            raise SQLiteMemoryContractError(
                "Invalid knowledge version reference for {}".format(entry_id)
            ) from error
        except Exception:
            self._conn.execute("ROLLBACK;")
            raise

    def get_knowledge_history(self, entry_id: str) -> Tuple[KnowledgeVersionRecord, ...]:
        self._ensure_open()
        _require_nonempty_text(entry_id, "entry_id")
        rows = self._conn.execute(
            """
            SELECT * FROM knowledge_versions
            WHERE entry_id = ?
            ORDER BY version ASC;
            """,
            (entry_id,),
        ).fetchall()
        return tuple(
            KnowledgeVersionRecord(
                entry_id=str(row["entry_id"]),
                version=int(row["version"]),
                statement=str(row["statement"]),
                status=str(row["status"]),
                parent_version=(
                    int(row["parent_version"])
                    if row["parent_version"] is not None
                    else None
                ),
                source_observation_id=(
                    str(row["source_observation_id"])
                    if row["source_observation_id"] is not None
                    else None
                ),
                recorded_revision=int(row["recorded_revision"]),
                created_at_utc=_parse_utc(str(row["created_at_utc"])),
                superseded_by_version=(
                    int(row["superseded_by_version"])
                    if row["superseded_by_version"] is not None
                    else None
                ),
            )
            for row in rows
        )

    def create_cycle_snapshot(
        self,
        correlation_id: str,
        *,
        scope_limit: int = MAX_EXISTING_MEMORY_OBSERVATIONS,
        include_archived: bool = False,
        snapshot_id: Optional[str] = None,
        _simulate_end_revision_drift: int = 0,
    ) -> Phase2MemorySnapshot:
        """Capture one cycle-bound Snapshot proving R_start == R_pinned == R_end."""
        self._ensure_open()
        _require_nonempty_text(correlation_id, "correlation_id")
        if (
            not isinstance(scope_limit, int)
            or isinstance(scope_limit, bool)
            or scope_limit <= 0
            or scope_limit > MAX_EXISTING_MEMORY_OBSERVATIONS
        ):
            raise SQLiteMemoryContractError(
                "scope_limit must be between 1 and {}".format(MAX_EXISTING_MEMORY_OBSERVATIONS)
            )
        if not isinstance(include_archived, bool):
            raise SQLiteMemoryContractError("include_archived must be a boolean")

        resolved_snapshot_id = snapshot_id or "snap-{}".format(new_id())
        scope_label = "all_experiences" if include_archived else "active_experiences"

        start_revision = self.current_revision()
        self._conn.execute("BEGIN;")
        try:
            pinned_row = self._conn.execute(
                "SELECT value FROM memory_meta WHERE key = 'revision';"
            ).fetchone()
            if pinned_row is None:
                raise SQLiteMemoryContractError("Store is not initialized")
            pinned_revision = int(pinned_row["value"])

            if include_archived:
                rows = self._conn.execute(
                    """
                    SELECT * FROM experiences
                    ORDER BY recorded_revision DESC, created_at_utc DESC, observation_id ASC
                    LIMIT ?;
                    """,
                    (scope_limit,),
                ).fetchall()
                count_row = self._conn.execute(
                    "SELECT COUNT(*) AS cnt FROM experiences;"
                ).fetchone()
            else:
                rows = self._conn.execute(
                    """
                    SELECT * FROM experiences
                    WHERE archived = 0
                    ORDER BY recorded_revision DESC, created_at_utc DESC, observation_id ASC
                    LIMIT ?;
                    """,
                    (scope_limit,),
                ).fetchall()
                count_row = self._conn.execute(
                    "SELECT COUNT(*) AS cnt FROM experiences WHERE archived = 0;"
                ).fetchone()

            total_scoped_count = int(count_row["cnt"])
            self._conn.execute("COMMIT;")
        except Exception:
            self._conn.execute("ROLLBACK;")
            raise
        end_revision = self.current_revision() + int(_simulate_end_revision_drift)

        if not (start_revision == pinned_revision == end_revision):
            raise SnapshotConsistencyError(
                "PHASE2_SNAPSHOT_REVISION_MISMATCH",
                "Snapshot revision mismatch: start={}, pinned={}, end={}".format(
                    start_revision, pinned_revision, end_revision
                ),
            )

        observations = tuple(self._row_to_observation(row) for row in rows)
        is_complete = total_scoped_count == len(observations)
        proof = SnapshotRevisionProof(
            start_revision=start_revision,
            pinned_revision=pinned_revision,
            end_revision=end_revision,
            authoritative_count=total_scoped_count,
            scope_label=scope_label,
        )
        return Phase2MemorySnapshot(
            snapshot_id=resolved_snapshot_id,
            source_revision="revision-{}".format(pinned_revision),
            captured_at_utc=utc_now(),
            freshness=FreshnessStatus.FRESH,
            complete=is_complete,
            observations=observations,
            correlation_id=correlation_id,
            revision_proof=proof,
        )

    def backup_to(self, backup_path: Union[str, Path]) -> Path:
        """Create a consistent SQLite online backup at an approved isolated path."""
        self._ensure_open()
        target_path = self._workspace.validate_database(backup_path)
        if str(target_path) == self._db_path:
            raise SQLiteMemorySafetyError("Backup destination must differ from source")
        dest_conn = sqlite3.connect(str(target_path), isolation_level=None)
        try:
            self._conn.backup(dest_conn)
        finally:
            dest_conn.close()
        return target_path

    @staticmethod
    def _row_to_observation(row: sqlite3.Row) -> Observation:
        source = SourceProvenance(
            source_id=str(row["source_id"]),
            producer=str(row["producer"]),
            acquisition_method=str(row["acquisition_method"]),
            acquired_at_utc=_parse_utc(str(row["acquired_at_utc"])),
            body_id=str(row["body_id"]) if row["body_id"] is not None else None,
            body_provenance_status=str(row["body_provenance_status"]),
        )
        return Observation(
            observation_id=str(row["observation_id"]),
            input_id=str(row["input_id"]),
            original_text=str(row["original_text"]),
            normalized_text=str(row["normalized_text"]),
            modality=str(row["modality"]),
            quality_status=str(row["quality_status"]),
            uncertainty=(
                str(row["uncertainty"]) if row["uncertainty"] is not None else None
            ),
            source=source,
            context_ref=(
                str(row["context_ref"]) if row["context_ref"] is not None else None
            ),
            created_at_utc=_parse_utc(str(row["created_at_utc"])),
        )
