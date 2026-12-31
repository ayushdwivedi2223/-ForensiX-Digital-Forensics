# FORENSIX
## Digital Forensics Investigation & Evidence Management Platform

**Project Type:** Advanced Cybersecurity Major Project  
**Development Mode:** Individual  
**Domain:** Digital Forensics and Cybersecurity

### 1. Project Overview

ForensiX is a centralized digital forensics investigation and evidence management platform designed to help investigators securely manage, examine, verify and document digital evidence.

### 2. Project Objectives

- Simplify digital evidence management.
- Extract file metadata automatically.
- Generate SHA-256 cryptographic hashes.
- Verify evidence integrity.
- Maintain chain-of-custody records.
- Generate structured forensic investigation reports.

### 3. Core Modules

1. User Authentication and Authorization
2. Investigation Case Management
3. Digital Evidence Management
4. Metadata Extraction Engine
5. SHA-256 Hash Analyzer
6. Evidence Integrity Verification
7. Chain of Custody Management
8. Investigation Timeline
9. Forensic Report Generation
10. Audit Logging

### 4. User Roles

**Administrator**
- Manage investigator accounts.
- Monitor investigations.
- Manage system settings.
- Review audit logs.

**Investigator**
- Create investigation cases.
- Upload and examine evidence.
- Verify evidence integrity.
- Maintain evidence records.
- Generate investigation reports.

### 5. Functional Requirements

- FR-01: User registration and authentication.
- FR-02: Role-based access control.
- FR-03: Investigation case creation.
- FR-04: Evidence file uploading.
- FR-05: Automatic metadata extraction.
- FR-06: SHA-256 hash generation.
- FR-07: Evidence integrity verification.
- FR-08: Chain-of-custody documentation.
- FR-09: Investigation timeline.
- FR-10: PDF report generation.
- FR-11: Audit logging.
- FR-12: Evidence search and filtering.

### 6. Non-Functional Requirements

- Secure authentication.
- Evidence integrity protection.
- Reliable file processing.
- Modular application architecture.
- Responsive user interface.
- Controlled evidence access.
- Consistent audit records.
- Proper error handling.

### 7. MVP Scope

The initial MVP will include:

- Investigator authentication.
- Case management.
- Evidence uploading.
- SHA-256 hashing.
- Metadata extraction.
- Evidence integrity verification.
- Basic forensic PDF reports.

### 8. Technology Stack

- React.js
- Tailwind CSS
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- JWT
- Argon2
- Python hashlib
- ExifTool
- ReportLab
- Git and GitHub
- Docker

### 9. Security Considerations

- Original evidence should be preserved.
- Evidence hashes should be recorded.
- Unauthorized evidence access must be restricted.
- Important activities must be logged.
- Passwords must never be stored in plaintext.
- Evidence storage must be protected.

### 10. Expected Outcome

A functional digital forensics platform that provides evidence management, metadata extraction, cryptographic integrity verification, chain-of-custody tracking and automated forensic reporting.