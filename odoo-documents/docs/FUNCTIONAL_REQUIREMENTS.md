# Functional Requirements – Odoo Documents

**Jira Task:** KAN-25
**Responsible:** Hưng
**Status:** Approved MVP Scope – Week 2
**Source:** Lecturer-provided `REQUIREMENTS.md` (not stored in this repository).

## 1. Introduction

### 1.1. Purpose

This document analyzes the business requirements for the Odoo Documents project and proposes functional requirements based on the provided Main Flows and RQ-CORE specifications.

The objectives are to:

- Identify the system actors and their business needs.
- Analyze the main business flows and their alternative or exceptional scenarios.
- Propose functional requirements that align with the project scope.
- Prioritize requirements using the MoSCoW method.
- Explain the reasons behind the proposed priorities.
- Maintain traceability to the original requirement IDs.

This document is a proposal for team discussion. It does not independently finalize the project's implementation scope.

### 1.2. Scope

The source specification lists seven candidate functions for the Odoo Documents project. These functions are retained in this analysis as candidates for the team's scope discussion; their inclusion in the source specification does not, by itself, establish that all seven must be delivered in the MVP.

| Requirement ID | Candidate Function                                                |
| -------------- | ----------------------------------------------------------------- |
| DOC-FR-01      | Organize folder structures and move documents                     |
| DOC-FR-02      | Upload files and process Markdown previews                        |
| DOC-FR-03      | Update, compare, and select document versions                     |
| DOC-FR-04      | Share, search, and access documents according to permissions      |
| DOC-FR-05      | Archive, revoke, and process document deletion                    |
| DOC-FR-06      | Classify documents and suggest folder locations using an AI model |
| DOC-FR-07      | Extract structured metadata using an AI model                     |

For planning purposes, the team prioritizes DOC-FR-01, DOC-FR-02, DOC-FR-04, and DOC-FR-06 for the first implementation increment. This prioritization defines the delivery order only. The final mandatory scope remains DOC-FR-01 through DOC-FR-07, including both DOC-AI-01 and DOC-AI-02.

The team leader has approved the first implementation increment as PFR-01, PFR-02, PFR-04, and PFR-06. PFR-03, PFR-05, and PFR-07 are scheduled for later implementation increments but remain mandatory final-scope requirements. Detailed policies that have not yet been approved remain pending and must not be treated as implementation commitments.

## 2. Actors Analysis

The system defines three primary business actors.

| Actor ID | Actor                         | Responsibilities                                                                                             | Business Needs                                                                             |
| -------- | ----------------------------- | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| ACT-01   | Folder Owner / Folder Manager | Organizes folder structures, manages documents, and controls access permissions within the authorized scope. | Create folders, move documents, organize folder structures, and manage access permissions. |
| ACT-02   | Contributor                   | Uploads and updates documents according to assigned permissions.                                             | Upload files, update existing documents, and create new document versions.                 |
| ACT-03   | Reader                        | Searches, views, and downloads documents they are authorized to access.                                      | Find and access relevant documents while respecting access restrictions.                   |

### 2.1. Actor Access Boundaries

- **Folder Owner / Folder Manager:** Can organize documents and manage permissions within the authorized scope.
- **Contributor:** Can upload and update documents only where the required permissions have been granted.
- **Reader:** Can search, view, and download only documents they are authorized to access.

All operations must be subject to server-side permission checks. Direct links, downloads, exports, and background operations must not bypass access restrictions.

### 2.2. Business Needs Summary

The actors have different responsibilities, but they share several business needs:

1. Documents must be organized in a clear folder structure.
2. Document content and version history must remain traceable.
3. Access must be restricted according to granted permissions.
4. Users must be able to identify and retrieve relevant documents.
5. Document processing and AI-generated suggestions must not compromise document integrity or access permissions.

**Source traceability:** Section 3 – Actors and Permissions; DOC-FR-01 to DOC-FR-05.

## 3. Business Flow Analysis

### 3.1. DOC-MF-01 – Organize Folder Structures and Move Documents

**Primary actor:** Folder Owner / Folder Manager

**Business objective:** Allow authorized users to organize documents into a structured folder hierarchy.

**Main flow:**

1. The user selects a parent folder and creates a new folder.
2. The system checks for duplicate names and folder hierarchy cycles.
3. The system applies default permissions according to the approved policy.
4. The user moves documents or folders to the desired location.
5. The system validates permissions after the move and displays the updated folder structure.

**Alternative and exceptional flows:**

- If the source or destination is outside the user's authorized scope, the operation must be rejected.
- If moving a folder changes sensitive permissions, authorized confirmation and an operation history must be required.
- A folder must not be moved into itself or any of its descendants.

**Business analysis:**

Folder organization is a foundational function because the remaining document operations depend on a consistent folder structure. Permission inheritance and hierarchy validation are important to prevent unauthorized access.

**Proposed requirement:** DOC-FR-01 – The system must support folder hierarchy management and document movement while enforcing permission and hierarchy constraints.

**Traceability:** DOC-MF-01, DOC-RQ-CORE-01, DOC-AC-01.

### 3.2. DOC-MF-02 – Upload Files and Process Markdown Previews

**Primary actors:** Contributor, System

**Business objective:** Allow authorized users to upload documents and obtain a traceable Markdown representation for preview and downstream processing.

**Main flow:**

1. The user selects a destination folder and provides document information.
2. The system validates file format, size, and name.
3. The system stores the original file privately, calculates its checksum, and assigns a version.
4. The system processes the file in the background while preserving its structure and source positions.
5. The system displays the processing result as ready or failed.

**Alternative and exceptional flows:**

- Unsupported or corrupted files must produce a clear error.
- Files containing insufficient text or problematic symbols must produce an appropriate warning.
- A successful upload must not automatically mean that document parsing has succeeded.
- Unsafe HTML or scripts in generated Markdown must not execute.

**Business analysis:**

Uploading and parsing are separate operations. The original document must remain available and traceable even when the generated preview fails.

**Proposed requirement:** DOC-FR-02 – The system must support private file uploads and asynchronous Markdown processing while preserving the original file and its derived representation.

**Traceability:** DOC-MF-02, DOC-RQ-CORE-02, DOC-AC-02.

### 3.3. DOC-MF-03 – Update, Compare, and Select Document Versions

**Primary actors:** Contributor and other users with relevant document permissions.

**Business objective:** Maintain document history and allow authorized users to identify the currently active version.

**Main flow:**

1. The user opens a document and views its current version.
2. The user uploads a new version with a change reason, where required by the approved workflow.
3. The system processes and validates the new version.
4. The system compares metadata or content when the format supports comparison.
5. The system publishes the new version and preserves previous versions.

**Alternative and exceptional flows:**

- If the new version fails processing, the current version must remain unchanged.
- If multiple users update the same document concurrently, the system must detect the conflict rather than silently overwriting changes.
- Historical references must continue to identify the correct historical content.

**Business analysis:**

Version management is necessary to preserve document integrity and provide a reliable history of changes. A failed or delayed processing job must not replace a newer version.

**Proposed requirement:** DOC-FR-03 – The system must support document version creation, comparison, and selection while maintaining immutable version history and a clearly identified current version.

**Traceability:** DOC-MF-03, DOC-RQ-CORE-03, DOC-AC-03.

### 3.4. DOC-MF-04 – Share, Search, and Access Documents

**Primary actors:** Authorized users who manage document sharing, Readers.

**Business objective:** Allow users to share and retrieve documents without violating access permissions.

**Main flow:**

1. An authorized user selects recipients and permitted actions.
2. The system validates the sharing scope, expiration conditions, and inherited permissions.
3. The system applies the sharing configuration and records who granted access.
4. Readers search for and open documents they are permitted to access.
5. The system checks permissions again when users preview, download, or access document content through other functions.

**Alternative and exceptional flows:**

- Invalid recipients must not receive access.
- Revoked permissions must prevent subsequent access, including through previously saved URLs.
- Search results and cached content must not expose documents outside the user's permissions.

**Business analysis:**

Access control must be consistent across all document access channels. Protecting only the user interface is insufficient because direct URLs, downloads, and background operations may otherwise bypass restrictions.

**Proposed requirement:** DOC-FR-04 – The system must support permission-based sharing, searching, viewing, and downloading with consistent server-side access validation.

**Traceability:** DOC-MF-04, DOC-RQ-CORE-04, DOC-AC-04.

### 3.5. DOC-MF-05 – Archive, Revoke, and Process Document Deletion

**Primary actors:** Users with relevant document lifecycle permissions.

**Business objective:** Manage document lifecycle operations while preserving access restrictions and historical references.

**Main flow:**

1. An authorized user selects a document for a lifecycle operation.
2. The system checks document references, retention constraints, and deletion restrictions.
3. The user selects an appropriate operation, such as archiving, moving to trash, or requesting deletion.
4. The system revokes access and handles dependent indexes according to the approved policy.
5. The system records the operation and supports restoration when permitted.

**Alternative and exceptional flows:**

- Permanent deletion must be blocked when retention restrictions apply.
- If index cleanup fails, the original document access check must still prevent unauthorized retrieval.
- Revoked documents must not remain available for downstream retrieval or RAG usage.

**Business analysis:**

Document deletion and archival affect more than the original file. Search indexes, cached content, and AI-related data must also respect the document's lifecycle state.

The retention period and detailed deletion policy must be confirmed by the team or business owner.

**Proposed requirement:** DOC-FR-05 – The system must support document archival, access revocation, and deletion handling while preserving lifecycle traceability.

**Traceability:** DOC-MF-05, DOC-RQ-CORE-05, DOC-AC-05.

### 3.6. DOC-MF-06 – AI Document Classification and Folder Suggestions

**Primary actor:** Authorized user with relevant document and folder permissions.

**Business objective:** Help users classify documents and identify suitable folder locations using a student-built AI model.

**Main flow:**

1. The user selects a document or an authorized processing scope.
2. The system validates access permissions and the document input.
3. The system creates a traceable prediction request.
4. The AI model processes the document and generates classification results.
5. The system validates the result and presents suggested document categories and folder candidates.
6. The user reviews, accepts, modifies, or rejects the suggestion.
7. If accepted, the system revalidates permissions and document versions before applying the permitted operation.
8. The system records the decision and its source information.

**Alternative and exceptional flows:**

- If the document is unclear or insufficiently readable, the model may return an unknown or abstained result.
- If the suggested folder is not accessible to the user, the system must not apply the suggestion.
- If the document or its permissions change, the previous suggestion must become invalid.
- If the model fails or times out, the original document workflow must remain usable.

**Business analysis:**

AI classification can reduce manual document organization work. However, the model must only provide suggestions. It must not silently move documents, change access permissions, or bypass user confirmation.

**Proposed requirement:** DOC-FR-06 – The system must provide AI-based document classification and folder suggestions using a student-built model, with traceable predictions and human confirmation.

**Traceability:** DOC-FR-06, DOC-MF-06, DOC-AC-06, DOC-AI-01-RQ-01 to DOC-AI-01-RQ-10.

### 3.7. DOC-MF-07 – AI Metadata Extraction

**Primary actor:** Authorized user with relevant document permissions.

**Business objective:** Help users extract structured metadata from documents according to approved document-type schemas.

**Main flow:**

1. The user selects a document and its applicable schema.
2. The system validates permissions, input quality, and schema compatibility.
3. The system creates a traceable prediction request.
4. The AI model extracts metadata from the document.
5. The system validates the extracted fields and presents values with source references and confidence information.
6. The user reviews, modifies, accepts, or rejects the proposed metadata.
7. If accepted, the system validates permissions and document versions before saving the metadata in the appropriate form.
8. The system records the decision and extraction provenance.

**Alternative and exceptional flows:**

- Ambiguous dates or multiple signatures must be handled without inventing unsupported values.
- Missing fields must be identified rather than filled with fabricated information.
- If parsing loses important information, the system must indicate the extraction limitation.
- If the source document or permissions change, the previous extraction result must become invalid.
- If the model fails, the original document workflow must remain usable.

**Business analysis:**

Metadata extraction can reduce manual data entry and improve document searchability. However, extracted information must remain traceable to the original document and must not overwrite source content without human confirmation.

**Proposed requirement:** DOC-FR-07 – The system must support schema-based metadata extraction using a student-built AI model, with source references, validation, and human confirmation.

**Traceability:** DOC-FR-07, DOC-MF-07, DOC-AC-07, DOC-AI-02-RQ-01 to DOC-AI-02-RQ-10.

## 4. Proposed Functional Requirements

The following requirements consolidate the business needs identified in the flow analysis.

| Proposed ID | Proposed Functional Requirement                                                                                                                                                      | Source Traceability                  |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------ |
| PFR-01      | The system shall allow authorized users to create and organize hierarchical folders and move documents while preventing invalid folder cycles and unauthorized operations.           | DOC-FR-01, DOC-MF-01, DOC-RQ-CORE-01 |
| PFR-02      | The system shall allow authorized users to upload files and generate traceable Markdown previews without replacing the original files or treating upload success as parsing success. | DOC-FR-02, DOC-MF-02, DOC-RQ-CORE-02 |
| PFR-03      | The system shall maintain document versions, support version comparison where possible, and identify the current version without losing historical content.                          | DOC-FR-03, DOC-MF-03, DOC-RQ-CORE-03 |
| PFR-04      | The system shall enforce permission checks for document sharing, searching, previewing, downloading, and exporting across applicable access channels.                                | DOC-FR-04, DOC-MF-04, DOC-RQ-CORE-04 |
| PFR-05      | The system shall support document archival, permission revocation, and deletion handling according to approved lifecycle policies.                                                   | DOC-FR-05, DOC-MF-05, DOC-RQ-CORE-05 |
| PFR-06      | The system shall provide AI-based document classification and folder suggestions, subject to permission validation and human confirmation.                                           | DOC-FR-06, DOC-MF-06, DOC-AC-06      |
| PFR-07      | The system shall provide AI-based metadata extraction according to approved schemas, with source traceability, validation, and human confirmation.                                   | DOC-FR-07, DOC-MF-07, DOC-AC-07      |

## 5. MoSCoW Prioritization

The MoSCoW method is used to classify requirements into four priority levels:

- **Must Have:** Essential requirements that must be satisfied.
- **Should Have:** Important requirements that should be implemented but are not independently critical to the core outcome.
- **Could Have:** Desirable improvements that may be considered if resources allow.
- **Won't Have (for this iteration):** Items explicitly proposed to be excluded from the current iteration.

### 5.1. Approved Prioritization

The following prioritization has been approved for the Week 2 implementation scope.

| Requirement ID | Delivery Phase Priority        | Reason                  |
| -------------- | ------------------------------ | ----------------------- | -------------------------------------------------------------------------------------------------------------- | --- |
| PFR-01         | Week 2 MVP                     | Must Have               | Folder organization provides the structure on which the other document-management workflows depend.            |
| PFR-02         | Week 2 MVP                     | Must Have               | Uploading documents is a basic capability for creating and managing document records.                          |
| PFR-03         | Later implementation increment | Must Have (final scope) | Version management is required for immutable history and source traceability.                                  |     |
| PFR-04         | Week 2 MVP                     | Must Have               | Permission-based access is a fundamental security requirement for document sharing and retrieval.              |
| PFR-05         | Later implementation increment | Must Have (final scope) | Lifecycle controls are mandatory; detailed retention and deletion policies remain pending G0 approval.         |     |
| PFR-06         | Week 2 MVP                     | Must Have               | AI classification and folder suggestion provide the selected AI capability for the initial scope.              |
| PFR-07         | Later implementation increment | Must Have (final scope) | Metadata extraction is the second mandatory AI capability; schema and data feasibility must be approved at G0. |     |

This prioritization defines the current delivery boundary. Any expansion of the MVP must be reviewed and approved before implementation.

### 5.2. Priority Interpretation

The approved delivery scope is interpreted as follows:

1. **First implementation increment:** PFR-01, PFR-02, PFR-04, and PFR-06.
2. **Later implementation increments:** PFR-03, PFR-05, and PFR-07.
3. **Final mandatory scope:** PFR-01 through PFR-07; both PFR-06 / DOC-AI-01 and PFR-07 / DOC-AI-02 are mandatory.
4. **Pending policy decisions:** Detailed behavior, technical constraints, performance thresholds, retention periods, metadata schemas, and other unapproved policies must be confirmed before implementation.

PFR-06 is selected for the first AI implementation increment. PFR-07 remains part of the mandatory final scope and will be implemented after its metadata schemas, dataset feasibility, and evaluation protocol are approved at G0..

## 6. Deferred Implementation and Pending Team Decisions

This section distinguishes between requirements that must be preserved and details that are not yet sufficiently defined.

### 6.1. Pending Decisions

| ID    | Pending Decision                                                                                 | Reason for Confirmation                                                                                                                              |
| ----- | ------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| PD-01 | Folder taxonomy and default permission inheritance                                               | The detailed folder classification and permission policy have not been finalized.                                                                    |
| PD-02 | Detailed folder movement permissions                                                             | The authorized roles and confirmation conditions for sensitive moves need agreement.                                                                 |
| PD-03 | Document retention and permanent deletion policy                                                 | The source does not define a specific retention period.                                                                                              |
| PD-04 | Metadata schemas for each document type                                                          | The fields and validation rules must be agreed upon before implementation.                                                                           |
| PD-05 | Parser warnings and handling of OCR-related limitations                                          | The expected warning behavior and supported cases require clarification.                                                                             |
| PD-06 | Detailed AI acceptance thresholds and evaluation decisions                                       | Model evaluation thresholds and related gates must be confirmed according to the AI requirements process.                                            |
| PD-07 | Role mapping for document ownership and lifecycle operations                                     | The exact mapping of document ownership, sharing, version management, and lifecycle permissions to the three primary actors requires team agreement. |
| PD-08 | Optional workflow details, including notifications, operation reasons, and metadata draft states | The source specification does not fully establish these details as mandatory behavior.                                                               |

### 6.2. Proposed Exclusions or Restrictions

The following behaviors should not be treated as permitted system behavior:

- AI must not automatically change folder permissions.
- AI must not silently move documents without the required user confirmation.
- AI must not overwrite original document content.
- Unauthorized users must not retrieve documents through direct links or cached results.
- A failed parsing operation must not be reported as successful merely because the file upload succeeded.
- A revoked document must not remain available to downstream retrieval or RAG processes.
- Retention periods and detailed business policies must not be invented without approval.

These restrictions are based on the source requirements and do not remove any candidate function from future consideration.

## 7. Traceability Matrix

The following matrix connects the proposed functional requirements to their original source requirements.

| Proposed Requirement | Original Functional Requirement | Main Flow | Core Requirement         | Acceptance Criteria |
| -------------------- | ------------------------------- | --------- | ------------------------ | ------------------- |
| PFR-01               | DOC-FR-01                       | DOC-MF-01 | DOC-RQ-CORE-01           | DOC-AC-01           |
| PFR-02               | DOC-FR-02                       | DOC-MF-02 | DOC-RQ-CORE-02           | DOC-AC-02           |
| PFR-03               | DOC-FR-03                       | DOC-MF-03 | DOC-RQ-CORE-03           | DOC-AC-03           |
| PFR-04               | DOC-FR-04                       | DOC-MF-04 | DOC-RQ-CORE-04           | DOC-AC-04           |
| PFR-05               | DOC-FR-05                       | DOC-MF-05 | DOC-RQ-CORE-05           | DOC-AC-05           |
| PFR-06               | DOC-FR-06                       | DOC-MF-06 | DOC-AI-01-RQ-01 to RQ-10 | DOC-AC-06           |
| PFR-07               | DOC-FR-07                       | DOC-MF-07 | DOC-AI-02-RQ-01 to RQ-10 | DOC-AC-07           |

## 8. Conclusion

This analysis identifies three primary actors and seven candidate functional requirements for the Odoo Documents project.

The first implementation increment prioritizes PFR-01, PFR-02, PFR-04, and PFR-06. The final mandatory scope remains PFR-01 through PFR-07. PFR-06 / DOC-AI-01 is the first AI capability to be implemented, while PFR-07 / DOC-AI-02 follows after G0 approval of its schemas, dataset feasibility, and evaluation protocol. Both AI capabilities require permission validation, source traceability, and human confirmation.

Unresolved policies, including retention periods, detailed permission inheritance, performance thresholds, and metadata schemas, remain pending and must not be treated as confirmed implementation requirements.

**Reference:** Lecturer-provided `REQUIREMENTS.md` (not stored in this repository).
