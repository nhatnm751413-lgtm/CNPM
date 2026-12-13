# Test Plan

## 1. Objectives

Verify ERP business workflows, custom module functionality,
access control, data integrity and deployment reliability.

## 2. Test Environment

- Windows 11 with Docker Desktop and WSL2.
- Odoo 19 Community.
- PostgreSQL 15.
- Main database: odoo_lab.
- Equipment test database: odoo_test.
- Maintenance test database: odoo_maintenance_test.

## 3. Test Strategy

| Area | Test Method |
|---|---|
| Docker deployment | Installation and smoke testing |
| Sales workflow | Manual end-to-end testing |
| Purchase workflow | Manual end-to-end testing |
| Lab Equipment | Manual and automated testing |
| Lab Sales Extension | Functional and regression testing |
| Lab Maintenance | Manual and automated testing |
| Access control | Role-based and negative testing |
| Persistence | Docker Compose restart testing |
| Backup and restore | Database and filestore recovery |

## 4. Maintenance Automated Test Cases

| ID | Expected Result |
|---|---|
| AT-01 | Request code generated automatically |
| AT-02 | Full maintenance workflow succeeds |
| AT-03 | Previous In Use status restored |
| AT-04 | Rejection reason validated and saved |
| AT-05 | Self-approval denied |
| AT-06 | Employee approval denied |
| AT-07 | Portal access denied |
| AT-08 | Duplicate active request blocked |
| AT-09 | Direct request state modification denied |
| AT-10 | Request deletion denied |
| AT-11 | Direct equipment maintenance denied |
| AT-12 | Employee access to another request denied |

## 5. Acceptance Criteria

- Required applications and custom modules are installed.
- Core business workflows complete successfully.
- Custom module tests pass.
- Unauthorized operations are rejected.
- Data survives container recreation.
- Backup can be restored with attachments.
- Source code and documentation are version controlled.

## 6. Test Evidence

- docs/evidence/
- docs/logs/
- docs/TEST_REPORT.md

## 7. Exclusions

Production load testing, full concurrency stress testing,
penetration testing and multi-company testing.
