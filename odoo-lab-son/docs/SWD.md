# Software Design Document

## 1. System Architecture

```mermaid
flowchart LR
    U[Web Browser] --> O[Odoo 19 Container]
    O --> P[PostgreSQL 15 Container]
    O --> A[Custom Addons]
    O --> F[Odoo Data Volume]
    P --> D[PostgreSQL Data Volume]
```

## 2. Module Architecture

```mermaid
flowchart TD
    B[Odoo Base] --> E[Lab Equipment]
    E --> M[Lab Maintenance]
    S[Odoo Sales] --> X[Lab Sales Extension]
```

## 3. Data Model

```mermaid
erDiagram
    EQUIPMENT_CATEGORY ||--o{ EQUIPMENT : contains
    EQUIPMENT ||--o{ MAINTENANCE_REQUEST : receives
    RES_USERS ||--o{ MAINTENANCE_REQUEST : requests
    RES_USERS o|--o{ MAINTENANCE_REQUEST : approves
```

## 4. Business Workflows

### Order to Cash

CRM Opportunity -> Quotation -> Sales Order ->
Delivery -> Customer Invoice -> Payment.

### Procure to Pay

Request for Quotation -> Purchase Order ->
Receipt -> Vendor Bill -> Payment.

### Maintenance

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Submitted
    Submitted --> Approved
    Submitted --> Rejected
    Approved --> InProgress
    InProgress --> Done
```

## 5. Implementation Design

- Python ORM models implement business logic.
- XML defines views, actions, menus and initial data.
- CSV defines model access permissions.
- Record rules restrict maintenance request visibility.
- Model inheritance extends existing Odoo functionality.
- SQL constraints enforce data integrity.
- Automated tests use Odoo TransactionCase.

## 6. Maintenance Integrity

The maintenance module uses row locking, a partial unique
index and an equipment revision field to protect workflow
integrity. Concurrent stress testing has not been performed.

## 7. Deployment Design

The application and database run in separate containers.
Named volumes preserve database and filestore data.
Custom addons are mounted from the local project directory.

## 8. Detailed Maintenance Design

See [Maintenance SWD](maintenance/SWD_MAINTENANCE.md).
