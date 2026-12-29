# Test Plan

## 1. Objectives

Verify ERP business workflows, custom module functionality,
access control, data integrity and deployment reliability.

## 2. Test Environment

- Windows 11 with Docker Desktop and WSL2 (Ubuntu).
- Odoo 19 Community.
- PostgreSQL 15.
- Main database: odoo_lab.
- Automated test database: odoo_test.

## 3. Test Strategy

| Area | Test Method |
|---|---|
| Docker deployment | Installation and smoke testing |
| Sales workflow (O2C) | Manual end-to-end testing |
| Purchase workflow (P2P) | Manual end-to-end testing |
| Manufacturing workflow (MRP) | Manual end-to-end testing |
| Lab Equipment | Manual and automated testing |
| Lab Sales Extension | Functional and regression testing |
| Lab Maintenance | Manual and automated testing |
| Access control | Role-based and negative testing |
| Persistence | Docker Compose restart testing |
| Backup and restore | Database and filestore recovery |

## 4. Automated Test Cases

| ID | Module | Test Method | Expected Result |
|---|---|---|---|
| AT-01 | `lab_equipment` | `test_auto_sequence` | Equipment code generated automatically (`EQ/xxxxx`) |
| AT-02 | `lab_equipment` | `test_total_value` | Total value computed accurately |
| AT-03 | `lab_equipment` | `test_state_buttons` | Equipment state buttons update status correctly |
| AT-04 | `lab_equipment` | `test_internal_cannot_delete` | Internal user deletion denied (`AccessError`) |
| AT-05 | `lab_equipment` | `test_portal_cannot_read` | Portal user read access denied (`AccessError`) |
| AT-06 | `lab_maintenance` | `test_sequence_and_approve_flow` | Request code generated (`MNT/xxxxx`) and full approve flow succeeds |
| AT-07 | `lab_maintenance` | `test_user_cannot_approve` | Normal user approval denied (`AccessError`) |
| AT-08 | `lab_maintenance` | `test_reject_requires_reason` | Rejection reason validated and saved (`UserError` when empty) |

## 5. Acceptance Criteria

- Required applications and custom modules are installed.
- Core business workflows (O2C, P2P, MRP) complete successfully.
- Custom module automated tests pass (`0 failed, 0 error(s) of 8 tests`).
- Unauthorized operations are rejected.
- Data survives container recreation.
- Backup can be restored with attachments.
- Source code and documentation are version controlled.

## 6. Test Evidence

- docs/evidence/
- docs/logs/test_run.log
- docs/TEST_REPORT.md

## 7. Exclusions

Production load testing, full concurrency stress testing,
penetration testing and multi-company testing.