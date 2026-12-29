-- Proposed fresh Phase 1 schema only.
-- This file is not executed by the application; persistence is disabled.
-- Future SQLite connections must enable foreign-key enforcement explicitly.
-- A future accepted observation write must atomically commit source,
-- experience, observation, evidence, event and audit records in one transaction.

CREATE TABLE schema_meta (
    schema_version INTEGER PRIMARY KEY,
    schema_id TEXT NOT NULL UNIQUE,
    created_at_utc TEXT NOT NULL
);

CREATE TABLE sources (
    source_id TEXT PRIMARY KEY,
    source_type TEXT NOT NULL,
    producer TEXT NOT NULL,
    acquisition_method TEXT NOT NULL,
    acquired_at_utc TEXT NOT NULL,
    origin_ref TEXT,
    context_ref TEXT,
    uncertainty TEXT,
    body_id TEXT,
    body_provenance_status TEXT NOT NULL
);

CREATE TABLE experiences (
    experience_id TEXT PRIMARY KEY,
    source_id TEXT NOT NULL REFERENCES sources(source_id),
    received_at_utc TEXT NOT NULL,
    occurred_at_utc TEXT,
    modality TEXT NOT NULL CHECK (modality = 'TEXT'),
    raw_content_ref TEXT,
    consent_scope TEXT NOT NULL,
    privacy_classification TEXT NOT NULL
);

CREATE TABLE observations (
    observation_id TEXT PRIMARY KEY,
    experience_id TEXT NOT NULL REFERENCES experiences(experience_id),
    normalized_content TEXT NOT NULL,
    modality TEXT NOT NULL CHECK (modality = 'TEXT'),
    quality_status TEXT NOT NULL,
    uncertainty TEXT,
    context_ref TEXT,
    created_at_utc TEXT NOT NULL,
    schema_version INTEGER NOT NULL
);

CREATE TABLE knowledge_items (
    knowledge_id TEXT PRIMARY KEY,
    claim_context_identity TEXT NOT NULL,
    created_at_utc TEXT NOT NULL
);

CREATE TABLE knowledge_versions (
    knowledge_version_id TEXT PRIMARY KEY,
    knowledge_id TEXT NOT NULL REFERENCES knowledge_items(knowledge_id),
    version_number INTEGER NOT NULL CHECK (version_number > 0),
    state TEXT NOT NULL CHECK (
        state IN (
            'RAW_EXPERIENCE',
            'OBSERVATION',
            'HYPOTHESIS',
            'UNDER_INVESTIGATION',
            'VERIFIED',
            'EXCEPTION',
            'DISPROVEN',
            'NEEDS_REVIEW'
        )
    ),
    content_ref TEXT,
    evidence_status TEXT NOT NULL,
    reason TEXT NOT NULL,
    actor TEXT NOT NULL,
    created_at_utc TEXT NOT NULL,
    supersedes_version_id TEXT REFERENCES knowledge_versions(knowledge_version_id),
    UNIQUE (knowledge_id, version_number)
);

CREATE TABLE evidence_records (
    evidence_id TEXT PRIMARY KEY,
    source_id TEXT REFERENCES sources(source_id),
    observation_id TEXT REFERENCES observations(observation_id),
    lineage_ref TEXT,
    context_ref TEXT,
    acquired_at_utc TEXT NOT NULL,
    quality_status TEXT NOT NULL,
    relevance_status TEXT NOT NULL,
    uncertainty TEXT
);

CREATE TABLE knowledge_evidence (
    knowledge_version_id TEXT NOT NULL
        REFERENCES knowledge_versions(knowledge_version_id),
    evidence_id TEXT NOT NULL REFERENCES evidence_records(evidence_id),
    relation_type TEXT NOT NULL,
    assessment_ref TEXT,
    PRIMARY KEY (knowledge_version_id, evidence_id, relation_type)
);

CREATE TABLE event_log (
    event_id TEXT PRIMARY KEY,
    stream_id TEXT NOT NULL,
    epoch_id TEXT NOT NULL,
    sequence INTEGER NOT NULL CHECK (sequence > 0),
    module_id TEXT NOT NULL,
    event_type TEXT NOT NULL,
    schema_version INTEGER NOT NULL,
    occurred_at_utc TEXT NOT NULL,
    correlation_id TEXT NOT NULL,
    status TEXT NOT NULL,
    reason_code TEXT,
    redacted_payload TEXT NOT NULL,
    UNIQUE (stream_id, epoch_id, sequence)
);

CREATE TABLE audit_log (
    audit_id TEXT PRIMARY KEY,
    transaction_id TEXT NOT NULL,
    correlation_id TEXT NOT NULL,
    actor TEXT NOT NULL,
    action TEXT NOT NULL,
    entity_ref TEXT NOT NULL,
    version_ref TEXT,
    reason TEXT NOT NULL,
    occurred_at_utc TEXT NOT NULL
);

CREATE TRIGGER knowledge_versions_no_update
BEFORE UPDATE ON knowledge_versions
BEGIN
    SELECT RAISE(ABORT, 'knowledge history is append-only');
END;

CREATE TRIGGER knowledge_versions_no_delete
BEFORE DELETE ON knowledge_versions
BEGIN
    SELECT RAISE(ABORT, 'knowledge history is append-only');
END;

CREATE TRIGGER event_log_no_update
BEFORE UPDATE ON event_log
BEGIN
    SELECT RAISE(ABORT, 'event history is append-only');
END;

CREATE TRIGGER event_log_no_delete
BEFORE DELETE ON event_log
BEGIN
    SELECT RAISE(ABORT, 'event history is append-only');
END;

CREATE TRIGGER audit_log_no_update
BEFORE UPDATE ON audit_log
BEGIN
    SELECT RAISE(ABORT, 'audit history is append-only');
END;

CREATE TRIGGER audit_log_no_delete
BEFORE DELETE ON audit_log
BEGIN
    SELECT RAISE(ABORT, 'audit history is append-only');
END;
