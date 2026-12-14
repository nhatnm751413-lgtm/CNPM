# SOFTWARE DESIGN DOCUMENT

# LAB MAINTENANCE

## 1. Document Information

- Project: Odoo ERP Lab
- Module: Lab Maintenance
- Technical Name: lab_maintenance
- Version: 19.0.1.0.0
- Author: Trương Anh Tuấn
- Platform: Odoo 19 Community
- Dependency: lab_equipment
- Status: Draft

## 2. Design Objectives

- Implement an equipment maintenance approval workflow.
- Enforce valid state transitions.
- Implement role-based access control.
- Prevent unauthorized workflow bypass.
- Preserve maintenance history.
- Extend existing equipment models without modifying Odoo core.

## 3. System Architecture

```mermaid
flowchart TD
    U[Employee / Manager]
    V[Odoo XML Views]
    B[Lab Maintenance Business Logic]
    E[Lab Equipment]
    S[Odoo Security]
    O[Odoo ORM]
    D[(PostgreSQL 15)]

    U --> V
    V --> B
    B --> E
    B --> S
    B --> O
    E --> O
    O --> D
```

### 3.1. Presentation Layer

Odoo Form View, List View, Search View and menus.

### 3.2. Business Logic Layer

Python models, workflow methods, validation,
authorization and equipment synchronization.

### 3.3. Data Access Layer

Odoo ORM and PostgreSQL database constraints.

## 4. Use Case Design

```mermaid
flowchart LR
    E[Maintenance Employee]
    M[Maintenance Manager]

    UC1([Create Request])
    UC2([Edit Own Draft])
    UC3([Submit Request])
    UC4([View Own Requests])
    UC5([Search and Filter])
    UC6([View All Requests])
    UC7([Approve Request])
    UC8([Reject Request])
    UC9([Start Maintenance])
    UC10([Complete Maintenance])
    UC11([View Maintenance History])

    E --> UC1
    E --> UC2
    E --> UC3
    E --> UC4
    E --> UC5
    E --> UC11

    M -->|Inherits employee functions| E
    M --> UC6
    M --> UC7
    M --> UC8
    M --> UC9
    M --> UC10
```

## 5. Database Design

### 5.1. Entity Relationship Diagram

```mermaid
erDiagram
    LAB_EQUIPMENT ||--o{ LAB_MAINTENANCE_REQUEST : has
    RES_USERS ||--o{ LAB_MAINTENANCE_REQUEST : requests
    RES_USERS o|--o{ LAB_MAINTENANCE_REQUEST : approves

    LAB_EQUIPMENT {
        int id PK
        string code
        string name
        string state
        boolean active
    }

    RES_USERS {
        int id PK
        string login
        int partner_id FK
    }

    LAB_MAINTENANCE_REQUEST {
        int id PK
        string name UK
        int equipment_id FK
        int requester_id FK
        int approver_id FK
        text reason
        text rejection_reason
        string state
        string previous_equipment_state
        datetime request_date
        datetime submitted_date
        datetime approval_date
        datetime rejection_date
        datetime start_date
        datetime completion_date
    }
```

### 5.2. Model Information

- Model: lab.maintenance.request
- Table: lab_maintenance_request
- Description: Equipment Maintenance Request

### 5.3. Data Dictionary

| Field                    | Type      | Required    | Description              |
| ------------------------ | --------- | ----------- | ------------------------ |
| name                     | Char      | Yes         | Unique request code      |
| equipment_id             | Many2one  | Yes         | Equipment reference      |
| requester_id             | Many2one  | Yes         | Request owner            |
| approver_id              | Many2one  | No          | Approval user            |
| reason                   | Text      | Yes         | Maintenance reason       |
| rejection_reason         | Text      | Conditional | Rejection reason         |
| state                    | Selection | Yes         | Workflow state           |
| previous_equipment_state | Selection | Conditional | Previous equipment state |
| request_date             | Datetime  | Yes         | Creation timestamp       |
| submitted_date           | Datetime  | Conditional | Submission timestamp     |
| approval_date            | Datetime  | Conditional | Approval timestamp       |
| rejection_date           | Datetime  | Conditional | Rejection timestamp      |
| start_date               | Datetime  | Conditional | Maintenance start        |
| completion_date          | Datetime  | Conditional | Maintenance completion   |

Conditional fields are enforced through workflow logic.

### 5.4. Relationships

- One equipment can have multiple maintenance requests.
- Each request belongs to one equipment.
- Each request has one requester.
- Each request may have one approver.
- Equipment and user references must preserve history.

### 5.5. Sequence

Request code format:

MR-00001
MR-00002
MR-00003

Generated using ir.sequence.

## 6. Workflow Design

### 6.1. State Diagram

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Submitted : Submit
    Submitted --> Approved : Approve
    Submitted --> Rejected : Reject
    Approved --> InProgress : Start
    InProgress --> Done : Complete
    Rejected --> [*]
    Done --> [*]
```

### 6.2. State Transition Matrix

| Current State | Action   | Next State  | Actor     |
| ------------- | -------- | ----------- | --------- |
| draft         | Submit   | submitted   | Requester |
| submitted     | Approve  | approved    | Manager   |
| submitted     | Reject   | rejected    | Manager   |
| approved      | Start    | in_progress | Manager   |
| in_progress   | Complete | done        | Manager   |

All other transitions are prohibited.

### 6.3. Equipment Synchronization

- Draft: Equipment state remains unchanged.
- Submitted: Equipment state remains unchanged.
- Approved: Equipment state remains unchanged.
- Rejected: Equipment state remains unchanged.
- In Progress: Equipment state becomes maintenance.
- Done: Restore previous equipment state.

The previous equipment state is captured when
maintenance actually starts.

## 7. Business Method Design

| Method           | Responsibility                      |
| ---------------- | ----------------------------------- |
| action_submit()  | Validate and submit own draft       |
| action_approve() | Approve submitted request           |
| action_reject()  | Reject with mandatory reason        |
| action_start()   | Start maintenance                   |
| action_done()    | Complete maintenance                |
| create()         | Enforce initial values and sequence |
| write()          | Prevent unauthorized field changes  |

All workflow methods must validate access rights,
record rules, current state and actor permissions.

## 8. Security Design

### 8.1. Security Groups

- group_maintenance_employee
- group_maintenance_manager

Manager inherits Employee.

### 8.2. Access Control List

| Group    | Read | Write | Create | Unlink |
| -------- | ---- | ----- | ------ | ------ |
| Employee | 1    | 1     | 1      | 0      |
| Manager  | 1    | 1     | 1      | 0      |
| Portal   | 0    | 0     | 0      | 0      |

### 8.3. Record Rules

Employee:

[('requester_id', '=', user.id)]

Manager:

[(1, '=', 1)]

### 8.4. Server-side Validation

- Validate group membership.
- Validate request ownership.
- Prevent self-approval.
- Validate current workflow state.
- Require a non-empty rejection reason.
- Prevent unauthorized direct state writes.
- Prevent unauthorized requester changes.
- Protect workflow-managed timestamps.
- Prevent direct creation in non-draft states.
- Prevent unauthorized equipment state changes.
- Prevent deletion of maintenance history.
- Do not rely on UI restrictions as security controls.
- Do not use client-supplied context as authorization.

## 9. Data Integrity

### 9.1. Unique Request Code

Request code must be unique at database level.

### 9.2. Concurrent Active Requests

Active states:

- submitted
- approved
- in_progress

Only one active request is allowed per equipment.

A PostgreSQL partial unique index is planned
to enforce this invariant under concurrent writes.

### 9.3. Equipment State Integrity

- Normal users cannot enter maintenance directly.
- Equipment cannot leave maintenance while an
  active maintenance operation is in progress.
- Equipment must be active and in an eligible state
  before maintenance starts.
- Equipment and request updates must be atomic.
- Equipment-level locking must be considered
  when coordinating concurrent state changes.
- Existing legacy maintenance records require
  explicit reconciliation.
- Equipment with active maintenance cannot be archived.
- Equipment quantity cannot be changed during active maintenance.
- Maintenance applies to the entire equipment record.
- Maintenance history and request counts must respect
  user access rights and record rules.
- Equipment cannot be created directly in Maintenance status.
- Equipment state updates must use the controlled
  maintenance workflow.

## 10. User Interface Design

### 10.1. Maintenance Request List

Columns:

- Request Code
- Equipment
- Requester
- Request Date
- State

### 10.2. Maintenance Request Form

Header:

- Submit
- Approve
- Reject
- Start Maintenance
- Complete
- Status Bar

Main Information:

- Request Code
- Equipment
- Requester
- Request Date
- Reason

Approval Information:

- Approver
- Approval Date
- Rejection Reason
- Rejection Date

Maintenance Information:

- Previous Equipment State
- Start Date
- Completion Date

### 10.3. Search View

Filters:

- My Requests
- Draft
- Submitted
- Approved
- Rejected
- In Progress
- Done

Group By:

- State
- Equipment
- Requester

### 10.4. Equipment Integration

Add maintenance history to the equipment form.

History visibility must follow maintenance
request access rights and record rules.

## 11. Module Structure

    lab_maintenance/
    |-- __init__.py
    |-- __manifest__.py
    |-- models/
    |   |-- __init__.py
    |   |-- maintenance_request.py
    |   `-- equipment.py
    |-- security/
    |   |-- maintenance_security.xml
    |   `-- ir.model.access.csv
    |-- data/
    |   `-- maintenance_sequence.xml
    |-- views/
    |   |-- maintenance_request_views.xml
    |   |-- equipment_views.xml
    |   `-- maintenance_menus.xml
    `-- tests/
        |-- __init__.py
        `-- test_maintenance.py

## 12. Requirements Traceability

| Requirement | Design Component               | Planned Test |
| ----------- | ------------------------------ | ------------ |
| FR-M01      | Request model                  | MT-T01       |
| FR-M02      | Sequence and unique constraint | MT-T02       |
| FR-M03      | Ownership and write validation | MT-T03       |
| FR-M04      | action_submit                  | MT-T04       |
| FR-M05      | action_approve                 | MT-T05       |
| FR-M06      | action_reject                  | MT-T06       |
| FR-M07      | action_start                   | MT-T07       |
| FR-M08      | action_done                    | MT-T08       |
| FR-M09      | Search view                    | MT-T09       |
| FR-M10      | Equipment history              | MT-T10       |
| FR-M11      | Workflow timestamps            | MT-T11       |
| FR-M12      | ACL and record rules           | MT-T12       |

Additional security and regression tests:

- MT-S01: Unauthorized approval.
- MT-S02: Self-approval.
- MT-S03: Invalid state transition.
- MT-S04: Direct state write.
- MT-S05: Concurrent active requests.
- MT-S06: Portal access.
- MT-S07: Unauthorized deletion.
- MT-S08: Direct equipment state modification.
- MT-S09: Unauthorized requester modification.
- MT-S10: Unauthorized initial state.

## 13. Design Constraints

- Single-company lab environment.
- Odoo 19 Community compatibility.
- No modification of Odoo core.
- No maintenance cost accounting.
- No spare-parts inventory integration.
- No automatic recurring maintenance.
- No cross-version migration guarantee.
- Existing equipment data must be preserved.
- Security applies to normal business users.

## 14. Deployment Strategy

- Back up the existing database.
- Create the new addon.
- Validate Python and XML syntax.
- Install the addon.
- Configure security groups.
- Reconcile legacy maintenance data.
- Perform functional and security testing.
- Run automated tests on a separate test database.
- Perform regression and upgrade testing.
- Update the test report.

## 15. Conclusion

The Lab Maintenance addon extends Lab Equipment
with a controlled maintenance approval workflow.

The design combines Odoo ORM, XML views, access
control, record rules, server-side validation
and database-level integrity.

Implementation and testing must verify that
the design satisfies the SRS requirements.

Document Status: Draft
