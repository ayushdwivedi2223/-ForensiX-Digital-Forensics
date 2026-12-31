# FORENSIX
## Database Architecture & Design

### 1. Database Overview

ForensiX uses PostgreSQL as its relational database management system.

**Database Name:** forensix_db  
**Database Engine:** PostgreSQL 18  
**Host:** localhost  
**Port:** 5433

### 2. Database Tables

The initial database consists of nine tables:

1. users
2. cases
3. evidence
4. evidence_metadata
5. custody_events
6. integrity_checks
7. audit_logs
8. reports
9. case_assignments

### 3. Table Relationships

- One user can create multiple investigation cases.
- One case can contain multiple evidence records.
- One evidence record can contain multiple metadata entries.
- One evidence record can have multiple custody events.
- One evidence record can have multiple integrity verification records.
- One user can generate multiple audit log entries.
- One case can have multiple reports.
- Cases and investigators have a many-to-many relationship through case_assignments.

### 4. Primary Keys

Every table uses a UUID-based primary key.

### 5. Foreign Keys

- cases.created_by references users.id
- evidence.case_id references cases.id
- evidence.uploaded_by references users.id
- evidence_metadata.evidence_id references evidence.id
- custody_events.evidence_id references evidence.id
- custody_events.performed_by references users.id
- integrity_checks.evidence_id references evidence.id
- integrity_checks.checked_by references users.id
- audit_logs.user_id references users.id
- reports.case_id references cases.id
- reports.generated_by references users.id
- case_assignments.case_id references cases.id
- case_assignments.user_id references users.id
- case_assignments.assigned_by references users.id

### 6. Evidence Integrity

Each evidence file receives a SHA-256 cryptographic hash during ingestion.

The recorded hash is used as the reference value for future integrity verification.

A mismatch between the recorded hash and the newly calculated hash generates an integrity warning.

### 7. Chain of Custody

Custody events maintain a chronological record of evidence handling activities.

Each event records:

- Evidence identifier
- User responsible
- Action performed
- Event timestamp
- Event details
- Previous event hash
- Current event hash

Custody records are designed to be append-only through application permissions and database controls.

### 8. Evidence Storage

Original evidence files are stored separately from relational database records.

The database stores evidence metadata, storage references and cryptographic hashes.

Access to stored evidence is restricted to authorized users.

### 9. Security Considerations

- Passwords are stored as secure password hashes.
- Role-based permissions control access.
- Evidence integrity is checked using SHA-256.
- Audit events record important application activities.
- Original evidence files should not be modified during analysis.
- Sensitive storage paths and database credentials must not be publicly exposed.

### 10. Future Implementation

The database will be implemented using SQLAlchemy and PostgreSQL through the FastAPI backend.

Database migrations will be managed using Alembic.