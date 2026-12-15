# Odoo 19 ERP Lab

## 1. Project Overview

An ERP laboratory project for the Software Engineering course.

Author: Truong Anh Tuan
University: University of Transport HCMC
Major: Management Information Systems

## 2. Technology Stack

- Odoo 19 Community Edition
- PostgreSQL 15
- Docker Desktop and Docker Compose
- Python and XML
- Windows 11 and WSL2
- Git, GitHub and Jira

## 3. Business Processes

- CRM and Sales: Opportunity to Cash
- Purchase and Inventory: Procure to Pay
- Invoicing and Payment

## 4. Custom Modules

| Module | Description |
|---|---|
| lab_equipment | Equipment and category management |
| lab_sale_extension | Internal project code on sales orders |
| lab_maintenance | Equipment maintenance approval workflow |

## 5. Quick Start

1. Install Docker Desktop.
2. Copy .env.example to .env.
3. Copy config/odoo.conf.example to config/odoo.conf.
4. Configure secure passwords.
5. Run docker compose up -d.
6. Open http://localhost:8069.
7. Create a database and install the required applications.
8. Update the Apps List and install the custom modules.

See docs/DEPLOYMENT.md for deployment details.

## 6. Documentation

- [Software Requirements](docs/SRS.md)
- [Software Design](docs/SWD.md)
- [Test Plan](docs/TEST_PLAN.md)
- [Test Report](docs/TEST_REPORT.md)
- [Data Dictionary](docs/DATA_DICTIONARY.md)
- [Role Matrix](docs/ROLE_MATRIX.md)
- [Deployment Guide](docs/DEPLOYMENT.md)

## 7. Security

Passwords, private configuration and database backups must
not be committed to Git.

## 8. Limitations

- Single-company laboratory scope.
- No production deployment or performance certification.
- No full concurrent transaction stress testing.
- Maintenance applies to an entire equipment record.
