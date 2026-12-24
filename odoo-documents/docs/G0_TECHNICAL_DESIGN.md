# G0 TECHNICAL DESIGN – ODOO DOCUMENTS

- Jira: KAN-32
- Responsible: Trương Anh Tuấn
- Platform: Odoo 19 Community
- Add-on: erp_documents_student
- Status: Proposed technical baseline – Pending validation

## 1. Purpose

Tài liệu xác định kiến trúc kỹ thuật, cấu trúc dữ liệu,
phân quyền, lưu trữ, quản lý phiên bản và phương án tích hợp
AI trước khi triển khai phân hệ Documents.

Phạm vi cuối cùng bao gồm đầy đủ PFR-01 đến PFR-07,
DOC-MF-01 đến DOC-MF-07, DOC-AI-01 và DOC-AI-02.

Việc chia increment chỉ thể hiện thứ tự triển khai,
không loại bỏ yêu cầu bắt buộc.

## 2. Technical Environment

| Component             | Technical decision           |
| --------------------- | ---------------------------- |
| ERP Platform          | Odoo 19 Community            |
| Database              | PostgreSQL 15                |
| Deployment            | Docker Compose               |
| Add-on                | erp_documents_student        |
| Dependencies          | base, mail                   |
| Backend               | Python, Odoo ORM             |
| Frontend              | Odoo XML Views               |
| File Storage          | Native ir.attachment         |
| Background Processing | Custom job model and ir.cron |
| AI Runtime            | Local Python Model Service   |
| AI Communication      | Internal HTTP/JSON           |
| Version Control       | Git and GitHub               |
| Project Management    | Jira                         |

Không phụ thuộc module documents hoặc knowledge Enterprise.

Không sử dụng API AI bên thứ ba.

Các phiên bản thư viện Python và Docker image phải được
khóa trước khi release để đảm bảo khả năng tái lập.

## 3. Native and Custom Components

| Requirement | Native                     | Custom                                |
| ----------- | -------------------------- | ------------------------------------- |
| PFR-01      | Odoo ORM                   | Folder hierarchy and movement         |
| PFR-02      | ir.attachment              | Upload workflow and parser            |
| PFR-03      | ir.attachment              | Version management and comparison     |
| PFR-04      | res.users, res.groups, ACL | Scoped permissions and sharing        |
| PFR-05      | ORM, ir.cron               | Lifecycle and retention               |
| PFR-06      | ORM                        | AI classification and folder proposal |
| PFR-07      | ORM                        | AI metadata extraction and review     |

Hành vi thực tế của ir.attachment phải được kiểm thử,
đặc biệt đối với truy cập trực tiếp và tải xuống.

## 4. Add-on Structure

    erp_documents_student/
        __init__.py
        __manifest__.py
        models/
            __init__.py
            folder.py
            document.py
            version.py
            access.py
            job.py
            ai_proposal.py
            metadata.py
            audit_log.py
        security/
            groups.xml
            ir.model.access.csv
            record_rules.xml
        views/
            folder_views.xml
            document_views.xml
            version_views.xml
            ai_proposal_views.xml
            menus.xml
        data/
            cron_data.xml
            configuration_data.xml
        services/
            __init__.py
            parser_service.py
            ai_client.py
        controllers/
            __init__.py
            document_controller.py
        tests/
            __init__.py
            test_folder.py
            test_document.py
            test_version.py
            test_security.py
            test_lifecycle.py
            test_ai_integration.py

Cấu trúc trên là kiến trúc mục tiêu.

KAN-33 chỉ khởi tạo các thành phần cần thiết để add-on
có thể cài đặt trên database sạch.

Không khai báo import hoặc XML file chưa tồn tại.

## 5. Data Model Design

### 5.1. erp.document.folder

Responsible: Dương Vĩnh Hưng

| Field        | Type                 | Description       |
| ------------ | -------------------- | ----------------- |
| name         | Char                 | Folder name       |
| parent_id    | Many2one             | Parent folder     |
| parent_path  | Char                 | Hierarchical path |
| child_ids    | One2many             | Child folders     |
| owner_id     | Many2one res.users   | Folder owner      |
| company_id   | Many2one res.company | Company boundary  |
| document_ids | One2many             | Documents         |
| active       | Boolean              | Active flag       |

Business rules:

- Folder name is required.
- Enable hierarchical parent storage.
- Prevent recursive folder relationships.
- Prevent cross-company parent relationships.
- Validate source and destination permissions when moving.
- Moving folders must not silently expand access rights.
- Folder paths are derived from stable folder identifiers.

### 5.2. erp.document

Responsible: Nhật and Trương Anh Tuấn

| Field              | Type                 | Description                  |
| ------------------ | -------------------- | ---------------------------- |
| name               | Char                 | Document name                |
| folder_id          | Many2one             | Current folder               |
| owner_id           | Many2one res.users   | Document owner               |
| company_id         | Many2one res.company | Company boundary             |
| version_ids        | One2many             | Version history              |
| current_version_id | Many2one             | Current approved version     |
| doc_type           | Selection            | Confirmed document type      |
| state              | Selection            | Lifecycle state              |
| retention_until    | Datetime             | Earliest eligible purge date |
| retention_hold     | Boolean              | Retention protection         |
| trashed_at         | Datetime             | Trash timestamp              |
| revision           | Integer              | Concurrency control revision |

Lifecycle states:

- active
- archived
- trashed

Permanent purge removes the document only through an
authorized lifecycle operation.

A minimal audit record may be retained according to
the approved audit retention policy.

Business rules:

- Document must belong to a valid folder.
- Document and folder must belong to the same company.
- Current version must belong to the same document.
- Current version may be empty before the first
  successful parse.
- Sensitive updates must validate the expected revision.
- Lifecycle operations must invalidate affected AI jobs.

### 5.3. erp.document.version

Responsible: Trương Anh Tuấn

| Field            | Type                   | Description               |
| ---------------- | ---------------------- | ------------------------- |
| document_id      | Many2one               | Parent document           |
| version_no       | Integer                | Sequential version number |
| attachment_id    | Many2one ir.attachment | Original file             |
| sha256           | Char                   | Original file checksum    |
| mimetype         | Char                   | Validated MIME type       |
| file_size        | Integer                | File size in bytes        |
| upload_state     | Selection              | Upload status             |
| parse_state      | Selection              | Parser status             |
| markdown_content | Text                   | Derived Markdown          |
| source_map       | Json                   | Page and source offsets   |
| parser_version   | Char                   | Parser version            |
| parse_warning    | Text                   | Parser warning            |
| change_reason    | Text                   | Version change reason     |

Use native Odoo create_uid and create_date
for version creation traceability.

Upload states:

- uploaded
- failed

If attachment or version creation fails,
the transaction must be rolled back.

A failed upload must not leave an orphan
attachment or an incomplete version record.

Failed upload attempts may be recorded
separately in sanitized error or audit logs.

Persisted versions must have a valid original
attachment before parsing begins.

Parse states:

- pending
- processing
- ready
- failed

Constraints:

- Unique combination of document_id and version_no.
- One private attachment per version.
- Original file and checksum are immutable.
- Version number must be positive.
- Historical versions must not be overwritten.

Version creation workflow:

1. Validate user permission and document revision.
2. Lock the document during version number allocation.
3. Create a private attachment and version record.
4. Create a parse job in the same transaction.
5. Parse the uploaded file asynchronously.
6. Store derived Markdown and source mapping.
7. Activate the version only after successful parsing
   and concurrency validation.
8. Preserve the previous current version if parsing fails.
9. Prevent an older parse job from replacing a newer
   current version.

Version comparison:

- Compare derived Markdown when both versions are ready.
- Display version number, checksum and change reason.
- Binary comparison is limited to file metadata/checksum.
- Selecting a historical version for viewing does not
  automatically change the current version.
- Restoring historical content creates a new version.

### 5.4. erp.document.access

Responsible: Võ Nguyễn Anh Chương

| Field        | Type               | Description                  |
| ------------ | ------------------ | ---------------------------- |
| folder_id    | Many2one           | Folder permission scope      |
| document_id  | Many2one           | Document permission scope    |
| user_id      | Many2one res.users | Permission recipient         |
| role         | Selection          | manager, contributor, reader |
| can_download | Boolean            | Download permission          |
| granted_by   | Many2one res.users | Permission issuer            |
| expires_at   | Datetime           | Optional expiration          |
| state        | Selection          | active, revoked, expired     |

Exactly one permission scope must be selected:
folder_id or document_id.

Access grants must be unique per user and resource scope.

Expired or revoked grants must not provide access.

Permission inheritance:

- Folder grants may apply to descendants.
- Document-specific grants may provide additional access.
- Effective permissions must respect company boundaries.
- Moving a document or folder must not silently expand
  effective permissions.
- Permission changes must invalidate affected AI results.

The exact ORM record-rule implementation must be
validated with positive and negative access tests.

### 5.5. erp.document.job

Responsible: Trương Anh Tuấn and Nguyễn Trọng Sơn

| Field           | Type                 | Description                       |
| --------------- | -------------------- | --------------------------------- |
| job_type        | Selection            | parse, classify, extract, cleanup |
| document_id     | Many2one             | Related document                  |
| version_id      | Many2one             | Input version                     |
| requester_id    | Many2one res.users   | Requesting user                   |
| company_id      | Many2one res.company | Company boundary                  |
| state           | Selection            | Processing state                  |
| idempotency_key | Char                 | Unique request key                |
| retry_count     | Integer              | Number of retries                 |
| max_retries     | Integer              | Retry limit                       |
| next_run_at     | Datetime             | Next eligible execution           |
| started_at      | Datetime             | Start timestamp                   |
| finished_at     | Datetime             | Finish timestamp                  |
| lease_until     | Datetime             | Worker claim expiration           |
| execution_token | Char                 | Worker claim identifier           |
| error_code      | Char                 | Standardized error code           |
| error_message   | Text                 | Sanitized error description       |

Job states:

- queued
- running
- done
- failed
- cancelled

Business rules:

- Idempotency key must be unique.
- Jobs must be created in the same transaction
  as their corresponding business request.
- Workers must claim jobs atomically.
- A job cannot be executed concurrently by two workers.
- Expired worker claims must be recoverable.
- Late responses from expired claims must be rejected.
- Retry must not duplicate business effects.
- Revalidate requester permissions before execution.
- Revalidate resource state before storing results.

### 5.6. erp.document.ai.proposal

Responsible: Nguyễn Trọng Sơn

| Field               | Type               | Description               |
| ------------------- | ------------------ | ------------------------- |
| ai_task             | Selection          | classify, extract         |
| document_id         | Many2one           | Related document          |
| version_id          | Many2one           | Input version             |
| job_id              | Many2one           | Background job            |
| requester_id        | Many2one res.users | Requesting user           |
| reviewer_id         | Many2one res.users | Reviewing user            |
| input_snapshot      | Json               | Immutable input reference |
| input_snapshot_hash | Char               | Snapshot checksum         |
| cutoff              | Datetime           | Input cutoff              |
| taxonomy_version    | Char               | Taxonomy version          |
| schema_version      | Char               | Metadata schema version   |
| model_version       | Char               | Model version             |
| checkpoint_checksum | Char               | Checkpoint checksum       |
| result_payload      | Json               | Original AI output        |
| reviewed_payload    | Json               | Human-reviewed output     |
| confidence          | Float              | Model confidence          |
| source_spans        | Json               | Source evidence           |
| state               | Selection          | Proposal state            |
| review_reason       | Text               | Review or override reason |
| reviewed_at         | Datetime           | Review timestamp          |

Proposal states:

- requested
- queued
- running
- proposed
- abstained
- accepted
- rejected
- applied
- failed
- expired

Editing an AI proposal must not overwrite the
original model output.

Acceptance and application must be validated
against the current document version and permissions.

The apply operation must be idempotent.

### 5.7. erp.document.metadata.schema

Responsible: Nguyễn Trọng Sơn

| Field      | Type      | Description                      |
| ---------- | --------- | -------------------------------- |
| name       | Char      | Schema name                      |
| code       | Char      | Stable schema identifier         |
| doc_type   | Selection | Supported document type          |
| version    | Char      | Schema version                   |
| definition | Json      | Field definitions and validators |
| active     | Boolean   | Availability                     |

Each schema version must define:

- Required and optional fields.
- Repeated fields.
- Data types and normalization.
- Missing-value handling.
- Source evidence requirements.
- Validation rules.

Schema versions used by existing AI results
must remain traceable.

### 5.8. erp.document.metadata

Responsible: Nguyễn Trọng Sơn

| Field        | Type               | Description            |
| ------------ | ------------------ | ---------------------- |
| document_id  | Many2one           | Parent document        |
| version_id   | Many2one           | Source version         |
| schema_id    | Many2one           | Metadata schema        |
| proposal_id  | Many2one           | Source AI proposal     |
| values       | Json               | Reviewed metadata      |
| source_spans | Json               | Source evidence        |
| confirmed_by | Many2one res.users | Confirming user        |
| confirmed_at | Datetime           | Confirmation timestamp |
| revision     | Integer            | Metadata revision      |

Confirmed metadata must not be overwritten
automatically by AI.

Missing or unsupported values must remain explicit.

Metadata must remain linked to the correct version.

### 5.9. erp.document.audit.log

Responsible: Võ Nguyễn Anh Chương

| Field          | Type                 | Description         |
| -------------- | -------------------- | ------------------- |
| actor_id       | Many2one res.users   | Responsible actor   |
| company_id     | Many2one res.company | Company boundary    |
| action         | Char                 | Business action     |
| resource_model | Char                 | Resource model      |
| resource_id    | Integer              | Resource identifier |
| before_value   | Json                 | Previous state      |
| after_value    | Json                 | New state           |
| reason         | Text                 | Operation reason    |
| event_time     | Datetime             | Event timestamp     |

Audit logs must not contain passwords, tokens,
raw file content or unnecessary personal data.

Ordinary users cannot edit or delete audit records.

## 6. Model Relationships

| Parent          | Child             | Relationship             |
| --------------- | ----------------- | ------------------------ |
| Folder          | Folder            | One-to-many              |
| Folder          | Document          | One-to-many              |
| Document        | Version           | One-to-many              |
| Document        | Current Version   | Many-to-one              |
| Version         | Attachment        | One-to-one by constraint |
| Folder          | Access Grant      | One-to-many              |
| Document        | Access Grant      | One-to-many              |
| Version         | Background Job    | One-to-many              |
| Version         | AI Proposal       | One-to-many              |
| AI Proposal     | Reviewed Metadata | One-to-many              |
| Metadata Schema | Metadata          | One-to-many              |

Deletion behavior must be explicit.

Use restrict for protected relationships.

Do not use uncontrolled cascade deletion for
documents, versions, attachments or AI evidence.

### 6.1. Company Boundary and Relationship Integrity

- Document versions inherit company scope from
  their parent document.
- Access grants inherit company scope from
  the selected folder or document.
- AI proposals and reviewed metadata inherit
  company scope from their parent document.
- Background jobs must use the same company
  as their related document.
- Related company_id fields may be stored
  where required for record-rule enforcement.
- Metadata schemas are shared configuration
  unless explicitly restricted by company.
- Cross-company relationships are prohibited.
- Company consistency must be validated
  before creating or updating related records.
- Record rules must respect the user's
  authorized company scope.

## 7. Security Architecture

### 7.1. Security Groups

| XML ID                           | Purpose                      |
| -------------------------------- | ---------------------------- |
| group_document_user              | Base Documents access        |
| group_document_reader            | Reader capability            |
| group_document_contributor       | Contributor capability       |
| group_document_manager           | Folder management capability |
| group_document_reviewer          | AI review capability         |
| group_document_retention_officer | Retention capability         |
| group_document_admin             | System configuration         |

Full XML IDs use the erp_documents_student prefix.

Group membership defines available capabilities.

Resource-level access grants define the actual scope.

### 7.2. Actor Mapping

| SRS Actor        | Technical Role                        |
| ---------------- | ------------------------------------- |
| End-User         | Reader, Contributor or Folder Manager |
| Reviewer         | AI Reviewer with resource permission  |
| Administrator    | Documents Administrator               |
| Local AI Service | Internal service identity             |

Retention Officer is a separate capability.

Reviewer permission does not automatically grant
access to all documents or folders.

### 7.3. Permission Matrix

| Operation          | Reader      | Contributor | Manager     | Reviewer    | Retention Officer |
| ------------------ | ----------- | ----------- | ----------- | ----------- | ----------------- |
| Search and preview | Scoped      | Scoped      | Scoped      | Scoped      | Scoped            |
| Download           | Conditional | Conditional | Conditional | Conditional | Conditional       |
| Upload             | No          | Scoped      | Scoped      | No          | No                |
| Create version     | No          | Scoped      | Scoped      | No          | No                |
| Manage folders     | No          | No          | Scoped      | No          | No                |
| Share and revoke   | No          | No          | Scoped      | No          | No                |
| Request AI         | No          | Scoped      | Scoped      | No          | No                |
| Review AI          | No          | No          | No          | Scoped      | No                |
| Archive and trash  | No          | No          | Scoped      | No          | Scoped            |
| Restore            | No          | No          | Conditional | No          | Scoped            |
| Permanent purge    | No          | No          | No          | No          | Conditional       |

Users may hold multiple capabilities.

Every operation must also validate resource scope.

Download permission policy:

- Manager and Contributor may download original
  files within their authorized resource scope.
- Reader requires an explicit download grant.
- Reviewer does not receive download permission
  solely from the review capability.
- Retention Officer may download files only
  within authorized retention operations.
- All download requests must validate company,
  resource scope and lifecycle state.
- Native attachment routes must enforce
  the same effective download policy.

Applying an AI result requires review permission
and the corresponding business write/move permission.

Administrator manages configuration and monitoring.

Administrator capability alone must not bypass
document-level business access rules.

### 7.4. Server-side Enforcement

- Use ACL for model-level permissions.
- Use Record Rules for resource-level visibility.
- Use business validators for sensitive operations.
- Apply company restrictions to every business model.
- Prevent unauthorized direct RPC operations.
- Prevent unauthorized attachment access.
- Separate preview permission from download permission.
- Check access before returning search or export results.
- Never use public attachment or access_token
  as internal authorization.
- Avoid unrestricted sudo operations.

Custom download controllers must verify access
before returning original file content.

Native attachment routes must also be tested.

A custom controller alone does not guarantee that
native download routes are secure.

## 8. Storage and Parser Design

### 8.1. Storage

Use native ir.attachment with Odoo-managed storage.

Original attachments must be private and linked
to the corresponding version record.

Use a persistent Docker volume for Odoo data.

PostgreSQL data and Odoo file storage must be
backed up and restored consistently.

Do not introduce external object storage in
the initial project architecture.

### 8.2. Upload Policy

Proposed development configuration:

| Parameter                 | Initial value      |
| ------------------------- | ------------------ |
| Allowed extensions        | PDF, DOCX, MD, TXT |
| Maximum file size         | 20 MiB             |
| Maximum AI input pages    | 100                |
| Public attachment         | Disabled           |
| Original file replacement | Prohibited         |

Validate extension, MIME type and actual file content.

Reject unsupported or invalid files.

Protect parsers against excessive resource consumption
and malformed compressed documents.

These limits are project configuration proposals,
not lecturer-defined acceptance thresholds.

### 8.3. Parser

Proposed local parser libraries:

- PyMuPDF for PDF text extraction.
- python-docx for DOCX extraction.
- Local text decoding for Markdown and TXT.
- Local OCR for scanned PDF when validated.

Parser outputs:

- Extracted text.
- Markdown preview.
- Source mapping.
- Parser version.
- Warnings and errors.

Sanitize derived content before rendering.

Do not execute embedded scripts or macros.

A scanned document without sufficient extracted text
must not be treated as successfully parsed.

OCR accuracy and resource feasibility must be validated
before the scanned-document workflow is accepted.

## 9. Lifecycle and Retention

Responsible: Võ Nguyễn Anh Chương

Lifecycle transitions:

- active -> archived
- active -> trashed
- archived -> active
- archived -> trashed
- trashed -> active
- trashed -> permanent purge

Proposed development policy:

- Trash recovery window: 30 days.
- Automatic permanent purge: disabled.
- Retention periods: configurable by document type.
- Missing retention policy: block permanent purge.
- Retention hold: block permanent purge.
- Permanent purge: authorized Retention Officer only.

The 30-day window is a proposed laboratory policy,
not a legal or enterprise retention requirement.

Before permanent purge:

1. Validate user permission.
2. Validate trash recovery period.
3. Validate retention policy and retention hold.
4. Check existing business references.
5. Revoke access and invalidate affected AI jobs.
6. Remove data according to the approved policy.
7. Preserve permitted audit evidence.

Do not implement permanent purge until retention
periods and reference-handling rules are approved.

Archive, trash and permission revocation must
block unauthorized access immediately.

Index cleanup must not be the primary security control.

## 10. Background Processing

Use erp.document.job with ir.cron as the proposed
internal background processing mechanism.

Initial development configuration:

| Parameter                  | Proposed value          |
| -------------------------- | ----------------------- |
| Polling interval           | 1 minute                |
| Maximum retries            | 3 after initial attempt |
| Retry delay                | 1, 5 and 15 minutes     |
| AI request timeout         | 120 seconds             |
| Initial worker concurrency | 1                       |
| Concurrent workload test   | 1 and 5 jobs            |

Execution requirements:

- Atomically claim eligible jobs.
- Persist job state before external inference.
- Do not hold document locks during inference.
- Recover expired worker claims.
- Reject stale worker responses.
- Retry transient failures only.
- Cancel or expire jobs with invalid permissions.
- Never duplicate business effects.

The implementation must follow Odoo transaction
boundaries and avoid uncontrolled manual commits.

Timeout, throughput and concurrency values must
be validated on the actual development environment.

## 11. Local AI Service

### 11.1. Architecture

Deploy a separate Python inference service
inside a private Docker network.

Proposed service name:

    documents-ai

Proposed internal endpoint:

    http://documents-ai:8000

Proposed API routes:

    GET  /health
    POST /v1/classify
    POST /v1/extract

The AI service must not expose a public host port.

Use an internal service credential and restrict
network access to authorized components.

Credentials must not be committed to GitHub.

AI service responsibilities:

- Load approved local checkpoints.
- Perform model inference.
- Return structured JSON results.
- Return confidence and source evidence.
- Support abstention and standardized errors.

Odoo responsibilities:

- Manage source documents and permissions.
- Create input snapshots.
- Manage jobs and review decisions.
- Validate AI results.
- Apply approved business changes.
- Maintain audit records.

The AI service must not write directly
to the Odoo database.

### 11.2. Request Contract

Common request fields:

- request_id
- idempotency_key
- ai_task
- document_id
- version_id
- input_snapshot_hash
- cutoff_timestamp
- text
- layout
- model_version

Additional DOC-AI-01 fields:

- taxonomy_version
- allowed_folders

Additional DOC-AI-02 fields:

- schema_version
- schema_definition

### 11.3. Response Contract

Common response fields:

- request_id
- input_snapshot_hash
- model_version
- checkpoint_checksum
- status
- confidence
- source_spans
- abstained
- unknown_reason
- error_code

DOC-AI-01 result:

- doc_type
- folder_candidates

DOC-AI-02 result:

- extracted_fields
- field_confidence
- field_source_spans
- missing_fields
- validation_warnings

Odoo must validate the response structure,
snapshot, model version and business permissions.

### 11.4. Error Codes

- invalid_input
- invalid_taxonomy
- invalid_schema
- permission_denied
- stale_snapshot
- model_unavailable
- timeout
- invalid_response
- internal_error

Abstention is a valid model outcome,
not a technical execution failure.

### 11.5. Input Snapshot

Snapshot must identify:

- Document and version identifiers.
- Original SHA-256 checksum.
- Parser version.
- Extracted input checksum.
- Requester and company.
- Cutoff timestamp.
- Taxonomy or schema version.
- Allowed folder identifiers.
- Model and checkpoint version.

Revalidate permissions:

1. When creating the request.
2. Before worker execution.
3. Before storing inference results.
4. Before applying reviewed results.

A changed version, invalid resource state or revoked
permission must invalidate affected proposals.

## 12. DOC-AI-01 Technical Baseline

Responsible: Nguyễn Trọng Sơn

Task: Document classification and folder suggestion.

Proposed model:

- Fine-tuned local text classifier.
- Document type prediction.
- Folder ranking within authorized candidates.
- Confidence calibration and abstention.

The exact backbone and training configuration
must be selected after feasibility evaluation.

Data requirements:

- At least 2,000 independent objects.
- At least 100 samples per business class.
- At least 30 test samples per business class.
- Group-based split by source object.
- Include unknown and difficult cases.
- Cross-check at least 20% of subjective labels.

Baselines:

1. TF-IDF classifier.
2. Keyword/template rules.

Proposed ablations:

1. Remove layout-related features.
2. Remove hierarchical folder-ranking information.

Ablations must match the final model architecture.

Quality thresholds from AI_REQUIREMENTS.md:

- Macro-F1 >= 0.75.
- Per-class Recall >= 0.60.
- ECE <= 0.10.
- Improvement >= 5 percentage points over
  the strongest baseline.
- Report 95% confidence intervals.

Taxonomy:

- Use the proposed taxonomy in AI_REQUIREMENTS.md.
- Include unknown.
- Map document types to stable folder identifiers.
- Never suggest unauthorized folders.
- Finalize taxonomy before training.

Acceptance:

- At least 30 integration cases.
- Analyze at least 20 actual model errors.
- Test model unavailable and timeout cases.
- Preserve human confirmation before applying.

Current feasibility status:

BLOCKED FOR TRAINING until dataset sources,
labeling protocol, model selection, hardware
and experiment protocol are validated.

## 13. DOC-AI-02 Technical Baseline

Responsible: Nguyễn Trọng Sơn

Task: Schema-based metadata extraction.

Proposed model:

- Fine-tuned local span/layout extractor.
- Schema-conditioned field extraction.
- Source evidence and field confidence.
- Explicit missing-value handling.

Proposed initial schema candidates:

### 13.1. Invoice Schema

- invoice_number: string
- invoice_date: date
- seller_name: string
- buyer_name: string
- currency: string
- total_amount: decimal
- line_items: repeated object

### 13.2. Purchase Order Schema

- po_number: string
- order_date: date
- supplier_name: string
- buyer_name: string
- currency: string
- total_amount: decimal
- line_items: repeated object

### 13.3. Contract Schema

- contract_number: string
- contract_date: date
- party_names: repeated string
- effective_date: date
- expiration_date: date
- contract_value: decimal
- currency: string

These are proposed schema candidates.

Required fields, optional fields, repeated-object
structure, normalization and missing-value rules
must be finalized before training.

Data requirements:

- At least 500 independent documents.
- At least 20 layout/schema/context variants.
- At least 100 independent test documents.
- At least 5 unseen variants in the test set.
- Human-confirmed field, value and source-span labels.

Baselines:

1. Regex/template extraction.
2. Unmodified base model.

Proposed ablations:

1. Remove layout information.
2. Remove schema conditioning.

Ablations must match the final model architecture.

Quality threshold:

- Macro field/span F1 >= 0.85.
- Report results per schema and difficult case.

Acceptance:

- At least 30 integration cases.
- Analyze at least 20 actual model errors.
- Validate source evidence and version linkage.
- Test timeout, abstention and permission changes.
- Require human confirmation before application.

Current feasibility status:

BLOCKED FOR TRAINING until schemas, dataset,
labeling protocol, model selection, hardware
and experiment protocol are validated.

## 14. XML ID Convention

Module prefix:

    erp_documents_student

| Component          | Proposed XML ID                |
| ------------------ | ------------------------------ |
| Root menu          | menu_documents_root            |
| Folder menu        | menu_document_folders          |
| Document menu      | menu_documents                 |
| AI proposal menu   | menu_document_ai_proposals     |
| Folder action      | action_document_folder         |
| Document action    | action_document                |
| Version action     | action_document_version        |
| AI proposal action | action_document_ai_proposal    |
| Folder list view   | view_document_folder_list      |
| Folder form view   | view_document_folder_form      |
| Document list view | view_document_list             |
| Document form view | view_document_form             |
| Version list view  | view_document_version_list     |
| Version form view  | view_document_version_form     |
| AI proposal form   | view_document_ai_proposal_form |
| Background cron    | ir_cron_document_jobs          |

Use stable XML IDs across increments.

Odoo 19 list views must use the appropriate
Odoo 19 view syntax.

## 15. Requirement Traceability

| PFR    | Main Flow | Source Requirement  | AC        | Owner  |
| ------ | --------- | ------------------- | --------- | ------ |
| PFR-01 | DOC-MF-01 | DOC-RQ-CORE-01      | DOC-AC-01 | Hưng   |
| PFR-02 | DOC-MF-02 | DOC-RQ-CORE-02      | DOC-AC-02 | Nhật   |
| PFR-03 | DOC-MF-03 | DOC-RQ-CORE-03      | DOC-AC-03 | Tuấn   |
| PFR-04 | DOC-MF-04 | DOC-RQ-CORE-04      | DOC-AC-04 | Chương |
| PFR-05 | DOC-MF-05 | DOC-RQ-CORE-05      | DOC-AC-05 | Chương |
| PFR-06 | DOC-MF-06 | DOC-AI-01-RQ-01..10 | DOC-AC-06 | Sơn    |
| PFR-07 | DOC-MF-07 | DOC-AI-02-RQ-01..10 | DOC-AC-07 | Sơn    |

All seven functions remain mandatory
within the final project scope.

## 16. Implementation Sequence

### Foundation

- Installable add-on skeleton.
- Folder and document models.
- Version foundation.
- Security groups and access rules.
- Private attachment handling.
- Background job foundation.

### Increment 1

- PFR-01: Folder hierarchy and movement.
- PFR-02: Upload and Markdown processing.
- PFR-04: Sharing, search and access control.
- PFR-06: AI classification and folder suggestion.

Version snapshots and lifecycle invalidation
foundations must be available where required.

AI implementation and training remain subject
to the corresponding G0 feasibility gates.

### Increment 2

- PFR-03: Complete version management.
- PFR-05: Complete lifecycle and retention.
- PFR-07: AI metadata extraction.

## 17. Testing Strategy

| Test ID | Test scope                                 | Related AC            |
| ------- | ------------------------------------------ | --------------------- |
| T-01    | Folder hierarchy and cycle prevention      | DOC-AC-01             |
| T-02    | Upload, parser and Markdown sanitization   | DOC-AC-02             |
| T-03    | Version integrity and concurrent updates   | DOC-AC-03             |
| T-04    | ACL, direct URL, download and export       | DOC-AC-04             |
| T-05    | Retention, revocation and lifecycle        | DOC-AC-05             |
| T-06    | AI classification and review               | DOC-AC-06             |
| T-07    | Metadata extraction and review             | DOC-AC-07             |
| T-08    | Queue, retry and idempotency               | Cross-functional      |
| T-09    | Clean database installation                | Technical             |
| T-10    | Offline AI execution and network isolation | DOC-AC-06 / DOC-AC-07 |

Additional security tests:

- Unauthorized RPC write.
- Cross-company access.
- Preview allowed but download denied.
- Direct native attachment URL access.
- Revoked permission during AI inference.
- Folder movement that changes inherited access.
- Concurrent version creation.
- Late parser response.
- Duplicate AI application.
- Retention hold and invalid purge.

Test evidence must include actual execution results.

Do not claim acceptance based only on screenshots,
source code or expected output.

## 18. Definition of Done

A feature is Done when:

- Its Jira task has clear acceptance criteria.
- Implementation matches the approved design.
- Requirement traceability is maintained.
- Positive and negative tests pass.
- Security boundaries are verified.
- No unresolved critical defects remain.
- Pull Request is reviewed by the team leader.
- Code is merged into main.
- Actual test evidence is available.

AI features additionally require:

- Legal and traceable datasets.
- Independent evaluation data.
- Learned checkpoints.
- Required baselines and ablations.
- Quantitative metrics and error analysis.
- Offline inference evidence.
- Human review and business integration.
- Required G0-G4 acceptance evidence.

## 19. G0 Decision Register

| ID    | Decision                          | Status                         |
| ----- | --------------------------------- | ------------------------------ |
| G0-01 | Odoo Community and dependencies   | Selected; environment verified |
| G0-02 | Custom model architecture         | Proposed baseline              |
| G0-03 | Folder hierarchy and taxonomy     | Pending taxonomy validation    |
| G0-04 | Attachment and parser             | Pending behavior tests         |
| G0-05 | Immutable versions and snapshots  | Proposed baseline              |
| G0-06 | Scoped ACL and security groups    | Pending security validation    |
| G0-07 | Retention and permanent purge     | Pending policy approval        |
| G0-08 | Internal job queue and AI service | Pending feasibility tests      |
| G0-09 | DOC-AI-01 data and model          | Blocked for training           |
| G0-10 | DOC-AI-02 schemas, data and model | Blocked for training           |
| G0-11 | XML ID convention                 | Proposed baseline              |
| G0-12 | Testing and Definition of Done    | Proposed baseline              |

G0 is not fully accepted until all mandatory
decisions and feasibility conditions are resolved.

An approved architecture draft does not constitute
AI training readiness or functional acceptance.

## 20. Open Decisions and Validation

| Item                | Owner        | Required evidence                           |
| ------------------- | ------------ | ------------------------------------------- |
| Attachment security | Nhật, Chương | Native route and ACL test results           |
| Parser and OCR      | Nhật         | Representative file processing results      |
| Folder taxonomy     | Hưng, Sơn    | Final taxonomy and mapping                  |
| Version concurrency | Tuấn         | Transaction and locking design validation   |
| Retention policy    | Chương       | Approved document-type retention table      |
| Queue reliability   | Tuấn         | Claim, retry and recovery validation        |
| AI-01 dataset       | Sơn          | Legal sources and data feasibility report   |
| AI-02 dataset       | Sơn          | Legal sources and schema feasibility report |
| AI hardware         | Sơn, Tuấn    | CPU/GPU/RAM and runtime measurements        |
| Performance targets | All members  | Approved measurement protocol               |

No missing evidence may be replaced by
fabricated results or assumed acceptance.

## 21. References

- PROJECT_SCOPE.md
- FUNCTION_CATALOG.md
- FUNCTIONAL_REQUIREMENTS.md
- NATIVE_CUSTOM_MAPPING.md
- SECURITY_AND_ACCEPTANCE.md
- AI_REQUIREMENTS.md
- SRS.md
- MAIN_FLOWS.md
- diagrams/AI_CONTEXT.md
- diagrams/USE_CASE.md
- diagrams/ACTIVITY_DIAGRAMS.md

Lecturer-provided references:

- REQUIREMENTS.md
- CUSTOMIZATION.md
- EXAMPLES.md

Lecturer-provided requirements take precedence
over internal design proposals.
