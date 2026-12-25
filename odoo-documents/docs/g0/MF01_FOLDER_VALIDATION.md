# MF01 – Folder Management Design Validation

- **Project:** Odoo Documents
- **Jira Task:** KAN-34
- **Responsible:** Dương Vĩnh Hưng
- **Main Flow:** DOC-MF-01
- **Functional Requirement:** DOC-FR-01
- **Acceptance Criteria:** DOC-AC-01
- **Platform:** Odoo 19.0 Community
- **Custom Add-on:** `erp_documents_student`
- **Status:** Design validation draft – Pending G0 decisions

---

## 1. Objective and Scope

This document validates the proposed business and technical design of DOC-MF-01 – Folder Management.

The validation covers:

- Folder model and its fields.
- Hierarchical folder structure.
- Folder creation and renaming.
- Folder and document movement.
- Circular relationship prevention.
- Permission validation.
- Example folder tree for demonstration.
- Test cases based on DOC-AC-01.
- Unverified items and pending decisions.

This document is limited to DOC-MF-01. It does not define or implement the upload, versioning, security, lifecycle, or AI classification features owned by other team members.

## 2. References

| Document | Relevant content |
|---|---|
| `SRS.md` | PFR-01, DOC-FR-01 and system scope |
| `MAIN_FLOWS.md` | DOC-MF-01 business flow |
| `FUNCTIONAL_REQUIREMENTS.md` | Folder hierarchy, movement and pending decisions |
| `G0_TECHNICAL_DESIGN.md` | `erp.document.folder` model design |
| `SECURITY_AND_ACCEPTANCE.md` | Permission matrix and DOC-AC-01 |
| `NATIVE_CUSTOM_MAPPING.md` | Native and custom component mapping |

## 3. Folder Model and Fields

### 3.1. Proposed model

The technical design proposes a custom Odoo model:

`erp.document.folder`

The model is responsible for representing folders and their hierarchical relationships.

Odoo 19 Community is the target platform. The current project design proposes a custom folder model rather than relying on the unavailable Enterprise Documents application.

### 3.2. Proposed fields

| Field | Type | Description |
|---|---|---|
| `name` | Char | Folder name |
| `parent_id` | Many2one | Parent folder |
| `parent_path` | Char | Hierarchical path |
| `child_ids` | One2many | Child folders |
| `owner_id` | Many2one (`res.users`) | Folder owner |
| `company_id` | Many2one (`res.company`) | Company boundary |
| `document_ids` | One2many | Documents belonging to the folder |
| `active` | Boolean | Active status |

The proposed document model is `erp.document`. Its `folder_id` field represents the current folder of a document.

### 3.3. Field relationship

- `parent_id` establishes the parent-child relationship between folders.
- `child_ids` provides access to child folders.
- `parent_path` stores the hierarchical path.
- `document_ids` represents documents associated with a folder.
- `company_id` provides the company boundary.
- `owner_id` identifies the folder owner.

The exact inverse-field declaration, relation configuration, deletion behavior and ORM implementation must be confirmed during technical implementation.

### 3.4. Model constraints

The technical design specifies the following business rules:

1. Folder name is required.
2. Hierarchical parent storage must be supported.
3. Recursive folder relationships must be prevented.
4. Cross-company parent relationships must be prevented.
5. Source and destination permissions must be validated during movement.
6. Moving folders must not silently expand access rights.
7. Folder paths must be derived from stable folder identifiers.

These are proposed design requirements, not evidence that the model has already been implemented or tested.

### 3.5. Proposed Odoo ORM Configuration

The proposed `erp.document.folder` model should use Odoo's hierarchical ORM support.

| Configuration | Proposed value | Purpose |
|---|---|---|
| `_parent_name` | `parent_id` | Identifies the parent relationship field |
| `_parent_store` | `True` | Enables optimized hierarchical storage |
| `parent_path` | `fields.Char(index=True)` | Stores the indexed hierarchical path |
| `parent_id` | `fields.Many2one('erp.document.folder', ondelete='restrict', check_company=True)` | References the parent folder |
| `child_ids` | `fields.One2many('erp.document.folder', 'parent_id')` | Represents child folders |
| `company_id` | `fields.Many2one('res.company', index=True)` | Defines the company boundary |
| `_check_company_auto` | `True` | Enables automatic company consistency checks on relevant relational fields |

**Inverse field relationship:**

- `parent_id` is the inverse Many2one field.
- `child_ids` is the corresponding One2many field.
- Both fields must reference the same model and relationship.

**Parent path behavior:**

When `_parent_store` is enabled, Odoo maintains `parent_path` based on the parent relationship. The field must be indexed.

The application should not manually construct or update `parent_path`.

**Company consistency:**

- Parent and child folders must satisfy the approved company-boundary policy.
- `check_company=True` should be applied to relevant relational fields.
- `_check_company_auto=True` enables automatic consistency checks during create and write operations.
- The final policy must clarify whether shared folders without a company are permitted.

**Folder deletion policy:**

1. Prevent permanent deletion of folders containing child folders.
2. Prevent permanent deletion of folders containing documents.
3. Use restrictive deletion behavior for parent-folder relationships.
4. Prefer archiving (`active=False`) when a folder is no longer needed.
5. Archiving must not automatically delete documents or child folders.

These configurations represent a proposed design and require validation against Odoo 19.0 before implementation.

## 4. Folder Tree Structure

### 4.1. Proposed hierarchy

The folder structure is represented by a self-referencing parent-child relationship.

Example:

```text
Documents
├── Finance
│   ├── Invoices
│   └── Financial Reports
├── Human Resources
│   ├── Employee Records
│   └── Recruitment
├── Contracts
│   ├── Supplier Contracts
│   └── Customer Contracts
└── Projects
    ├── Project A
    └── Project B
```

**Important:** This tree is an illustrative demonstration example only. It is not the approved project taxonomy. Final folder taxonomy and mapping remain pending coordination with Sơn.

### 4.2. Hierarchy validation

Before saving a folder relationship, the system must validate:

- The selected parent folder exists.
- The user has permission to perform the operation.
- The parent and child belong to the same company.
- The new relationship does not create a circular hierarchy.
- The folder name satisfies the approved naming rules.

### 4.3. Folder path

The proposed `parent_path` field represents the hierarchical path.

The technical design requires paths to be derived from stable folder identifiers rather than relying only on folder names.

This helps preserve folder identity when a folder is renamed.

The exact path-generation and update mechanism remains subject to ORM implementation validation.

## 5. Folder Creation and Rename Rules

### 5.1. Create folder

Proposed workflow:

1. User opens Documents.
2. System displays folders accessible to the user.
3. User selects a parent folder.
4. User enters a folder name.
5. System validates the required name.
6. System checks for duplicate names according to the approved naming policy.
7. System validates parent permissions and company consistency.
8. System saves the folder.
9. System refreshes the folder tree.

Expected behavior:

- Folder name cannot be empty.
- Unauthorized users cannot create folders.
- Invalid parent relationships must be rejected.
- Failed operations must not leave partially created folder records.

The exact duplicate-name scope (same parent, same company, or another approved scope) has not been finalized.

### 5.2. Rename folder

Proposed workflow:

1. User selects an existing folder.
2. System validates the user's folder-management permission.
3. User enters the new name.
4. System validates the new name and applicable duplicate-name rules.
5. System saves the updated name.
6. System refreshes the folder tree.

The rename operation must not change the folder's identity or unintentionally modify its children, documents, company boundary or permissions.

The detailed audit requirements for ordinary rename operations should be confirmed with the team.

## 6. Folder and Document Movement

### 6.1. Move folder

Before moving a folder, the system must validate:

- Source folder exists.
- Destination folder exists.
- User has permission over the source.
- User has permission over the destination.
- Source and destination belong to the same company.
- Destination is not the source itself.
- Destination is not a descendant of the source.
- The operation does not silently broaden effective permissions.

If the move changes sensitive permissions, authorized confirmation and operation history are required.

### 6.2. Move document

The proposed document model uses `folder_id` to identify the current folder.

Before changing `folder_id`, the system must validate:

- Document exists.
- Source folder is valid.
- Destination folder exists.
- User has the required source and destination permissions.
- Document and destination folder satisfy company-boundary rules.
- Effective permissions after movement remain compliant with the approved policy.

The exact role mapping and inheritance behavior remain subject to G0 decisions.

### 6.3. Movement failure

If validation fails:

- Reject the operation.
- Preserve the original parent relationship or document folder.
- Do not partially update the folder tree.
- Return an appropriate error message.

## 7. Circular Relationship Prevention

### 7.1. Invalid relationships

The following relationships must be rejected:

**Case 1: Folder moved into itself**

```text
Before:
A
└── B

Invalid:
A
└── A
```

**Case 2: Folder moved into its descendant**

```text
Before:
A
└── B
    └── C

Invalid:
A
└── B
    └── A
```

### 7.2. Validation rule

When moving folder A to destination D:

1. Reject if A and D are the same record.
2. Reject if D is a descendant of A.
3. Validate the proposed parent relationship before saving.
4. Perform validation on the server side.
5. Preserve the original hierarchy if validation fails.

Cycle prevention must not depend only on frontend restrictions.

The final ORM implementation and concurrency handling require technical validation.

### 7.3. Concurrent Folder Movement and Cycle Prevention

A simple parent-child validation is not sufficient when multiple transactions attempt to move folders concurrently.

**Example scenario:**

Initial hierarchy:

- Folder A and Folder B are separate folders.

Two transactions execute concurrently:

- Transaction T1 attempts to move Folder A into Folder B.
- Transaction T2 attempts to move Folder B into Folder A.

If both transactions validate against outdated hierarchy information, a circular relationship may be created.

**Proposed protection strategy:**

1. Acquire a transaction-level lock before validating a folder movement.
2. Use a consistent locking mechanism for folder movements within the same company.
3. Re-read the current folder hierarchy after acquiring the lock.
4. Validate that the destination is neither the source folder nor one of its descendants.
5. Validate company consistency and source/destination permissions.
6. Update the parent relationship only after all validations succeed.
7. Keep the parent relationship update and associated hierarchy changes within the same database transaction.
8. Release the transaction-level lock automatically when the transaction commits or rolls back.

**Expected behavior for concurrent A-to-B and B-to-A movements:**

- The first transaction acquires the lock and performs its validation.
- If valid, it updates the folder relationship and commits.
- The second transaction waits until the first transaction finishes.
- After acquiring the lock, the second transaction re-reads the updated hierarchy.
- The second transaction detects that its proposed movement would create a circular relationship and rejects the operation.
- The original valid hierarchy remains intact.

**Failure handling:**

- Reject the invalid movement.
- Roll back the failed transaction.
- Preserve the last valid folder hierarchy.
- Return an appropriate validation error.

**Technical validation required:**

The exact locking mechanism, transaction isolation behavior and ORM cache handling must be verified against Odoo 19.0 and PostgreSQL.

This is a proposed concurrency-control design, not an implemented feature.

## 8. Permission Validation

### 8.1. Proposed role matrix

According to `SECURITY_AND_ACCEPTANCE.md`:

| Operation | Folder Owner / Manager | Contributor | Reader |
|---|---|---|---|
| Create folder | Allowed | Denied | Denied |
| Rename folder | Allowed | Denied | Denied |
| Move folder | Allowed | Denied | Denied |
| Move document | Subject to approved scope and permissions | Subject to approved scope and permissions | Denied |

The detailed document-movement permission mapping must be confirmed against the approved policy.

### 8.2. Server-side validation

Permission checks must be enforced on the server using the approved Odoo ACL, Record Rules and business validation mechanisms.

Hiding a button in the user interface is not sufficient.

For movement operations, both source and destination permissions must be checked.

### 8.3. Permission inheritance

Moving a folder or document must not silently expand access rights.

If a movement causes a sensitive permission change:

- Require confirmation from an authorized user.
- Record the operation history.
- Apply only the approved permission policy.

AI folder suggestions must never automatically change ACL or move documents.

## 9. AI Folder Taxonomy Coordination

The technical design assigns folder taxonomy validation to Hưng and Sơn.

The current G0 design requires:

- A final folder taxonomy.
- A mapping between document types and stable folder identifiers.
- An explicit unknown category or equivalent handling.
- AI suggestions restricted to authorized destination folders.

The proposed taxonomy has not been finalized.

Coordination with Sơn should confirm:

1. Folder categories and hierarchy.
2. Document-type-to-folder mapping.
3. Stable folder identifiers.
4. Handling of unknown or ambiguous document types.
5. Restrictions on suggesting folders outside the user's authorized scope.

**Boundary of responsibility:** This document records the folder structure requirements for DOC-MF-01. AI model selection, dataset preparation, training and evaluation remain outside KAN-34.

## 10. Test Cases Based on DOC-AC-01

## 10. Test Cases

| Test ID | Scenario | Expected Result | Related Requirement |
|---|---|---|---|
| TC-01 | Move folder A into itself | Operation is blocked | DOC-AC-01 |
| TC-02 | Move folder A into descendant B | Operation is blocked | DOC-AC-01 |
| TC-03 | Move folder into a destination outside the user's permission scope | Operation is rejected | DOC-AC-01 |
| TC-04 | AI proposes a folder or classification change | ACL is not automatically modified | DOC-AC-01 |
| TC-05 | Create folder with an empty name | Operation is rejected | Folder name required |
| TC-06 | Create folder under an inaccessible parent | Operation is rejected | Server-side permission |
| TC-07 | Move folder across company boundaries | Operation is rejected | Company consistency |
| TC-08 | Move folder where sensitive permissions would change | Authorized confirmation and operation history are required | Permission policy |
| TC-09 | Rename folder without folder-management permission | Operation is rejected | Permission matrix |
| TC-10 | Move document to an unauthorized destination | Operation is rejected and original folder is preserved | DOC-FR-01 |
| TC-11 | Create a folder under a valid parent | Folder is created successfully | Folder creation |
| TC-12 | Rename an existing folder with a valid name | Name is updated; folder identity and children remain unchanged | Folder renaming |
| TC-13 | Move a folder to a valid destination | Parent relationship and hierarchy are updated successfully | Folder movement |
| TC-14 | Move a document to an authorized destination | Document's folder is updated successfully | Document movement |
| TC-15 | Two transactions concurrently move A into B and B into A | One operation is rejected after revalidation; hierarchy remains acyclic | DOC-AC-01 |
| TC-16 | Delete a folder containing child folders or documents | Deletion is rejected | Folder deletion policy |
| TC-17 | Archive a folder | Folder becomes inactive without deleting its contents | Folder archival |

These test cases define expected behavior. They do not represent completed test execution.

Actual execution results and evidence must be added only after implementation and testing.

## 11. Unverified Items and Open Questions

| ID | Item | Current status | Required action |
|---|---|---|---|
| UV-01 | Actual implementation of `erp.document.folder` | Not verified | Inspect the implemented model after G0 |
| UV-02 | Exact ORM configuration for `parent_path` | Not verified | Validate on Odoo 19 |
| UV-03 | Duplicate folder-name scope | Pending | Agree on naming policy |
| UV-04 | Default permission inheritance | Pending PD-01 | Coordinate with the team |
| UV-05 | Detailed folder movement permissions | Pending PD-02 | Agree on authorized roles and confirmation |
| UV-06 | Final folder taxonomy | Pending | Coordinate with Sơn |
| UV-07 | Document movement permission mapping | Not fully specified | Confirm with the responsible security owner |
| UV-08 | Actual cycle-prevention tests | Not executed | Verify after implementation |
| UV-09 | Actual cross-company validation tests | Not executed | Verify after implementation |
| UV-10 | Concurrent movement behavior | Not verified | Determine transaction and concurrency strategy |
| UV-11 | Folder movement transaction locking | Proposed | Validate locking strategy on Odoo 19 and PostgreSQL |
| UV-12 | Folder deletion restrictions | Proposed | Validate ORM deletion behavior and document relationships |
### 11.1. Pending decisions

Two relevant pending decisions are explicitly recorded in `FUNCTIONAL_REQUIREMENTS.md`:

- **PD-01:** Folder taxonomy and default permission inheritance.
- **PD-02:** Detailed folder movement permissions.

These decisions must not be treated as finalized by this validation document.

## 12. Conclusion

The proposed DOC-MF-01 design uses a custom `erp.document.folder` model with a self-referencing parent-child relationship.

The design identifies the main fields, folder hierarchy, creation and movement requirements, cycle-prevention rules and permission-validation principles.

The most important technical constraints are:

1. Prevent recursive folder relationships.
2. Validate source and destination permissions.
3. Prevent cross-company parent relationships.
4. Prevent unauthorized operations.
5. Avoid silent expansion of access rights during movement.
6. Preserve the original state when an operation is rejected.

The design is sufficiently described as a proposed baseline for further G0 review. However, folder taxonomy, permission inheritance, detailed movement permissions and actual ORM behavior still require confirmation.

**Validation status:** Proposed design documented; pending G0 decisions and technical implementation verification.
