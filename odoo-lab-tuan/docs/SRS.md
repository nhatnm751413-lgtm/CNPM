# Software Requirements Specification

## 1. Purpose

Implement an ERP laboratory system using Odoo 19 and develop
custom modules without modifying Odoo core source code.

## 2. Scope

- Customer and supplier management.
- CRM, sales, purchasing, inventory and invoicing.
- Equipment management.
- Sales order project references.
- Equipment maintenance approval.

## 3. Actors

- System Administrator
- Internal User
- Sales and Purchase Users
- Maintenance Employee
- Maintenance Manager
- Portal User

## 4. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | Manage customers and suppliers |
| FR-02 | Manage products and inventory |
| FR-03 | Process sales orders and deliveries |
| FR-04 | Process purchase orders and receipts |
| FR-05 | Manage invoices, bills and payments |
| FR-06 | Manage equipment categories |
| FR-07 | Manage equipment with unique codes |
| FR-08 | Calculate equipment total value |
| FR-09 | Search and group equipment records |
| FR-10 | Add internal project codes to sales orders |
| FR-11 | Create and submit maintenance requests |
| FR-12 | Approve or reject maintenance requests |
| FR-13 | Start and complete approved maintenance |
| FR-14 | Restore previous equipment status |
| FR-15 | Maintain request history and access control |

## 5. Non-functional Requirements

| ID | Requirement |
|---|---|
| NFR-01 | Docker-based deployment |
| NFR-02 | Persistent database and filestore |
| NFR-03 | Server-side access control |
| NFR-04 | Database integrity constraints |
| NFR-05 | Modular and maintainable source code |
| NFR-06 | Manual and automated testing |
| NFR-07 | Version control and documentation |
| NFR-08 | Backup and recovery capability |

## 6. Business Rules

- Equipment codes must be unique.
- Equipment quantity must be positive.
- Unit price cannot be negative.
- Total value equals quantity multiplied by unit price.
- Project codes on sales orders are optional.
- Maintenance requests require manager approval.
- Managers cannot approve their own requests.
- Only one active maintenance request is allowed per equipment.
- Maintenance history cannot be deleted by business users.

## 7. Detailed Maintenance Requirements

See [Maintenance SRS](maintenance/SRS_MAINTENANCE.md).

## 8. Out of Scope

Production infrastructure, multi-company maintenance,
maintenance costs, spare parts and preventive scheduling.
