# Odoo 19 Community ERP Lab 

## 1. Project Overview

This project focuses on deploying, configuring, and customizing an **Odoo 19.0 Community** Enterprise Resource Planning (ERP) system in a local containerized environment for a small trading and manufacturing enterprise (**ABC Trading & Manufacturing**)[cite: 1, 11, 37]. 

The primary objectives include:
* Setting up a reproducible local ERP environment using Docker and Docker Compose with persistent data storage[cite: 1, 3, 38].
* Configuring core master data, company localization (Vietnam / VND), and role-based access control (RBAC)[cite: 11, 12, 15].
* Executing end-to-end integrated ERP workflows across departments[cite: 1, 17, 18].
* Developing custom Odoo addons using Python ORM and XML views without modifying the Odoo core source code[cite: 1, 19].
* Implementing automated testing (`TransactionCase`), User Acceptance Testing (UAT), backup/restore procedures, and collaborative Git/GitHub version control[cite: 31, 32, 34, 38].

  ---

## 2. Technology Stack

| Layer / Component | Technology / Version | Role & Purpose |
| :--- | :--- | :--- |
| **ERP Platform** | Odoo `19.0` Community (LGPL-3) | Core web server, Python framework, ORM, and standard ERP applications[cite: 2, 6]. |
| **Database** | PostgreSQL `15` | Relational database for persistent storage of master and transactional ERP data[cite: 3, 6]. |
| **Containerization** | Docker Desktop & Docker Compose | Service orchestration (`web` and `db`), isolated networking, and persistent volumes (`db_data`, `odoo_data`)[cite: 3, 4, 8]. |
| **Backend & ORM** | Python 3 (Odoo ORM API) | Custom business models, computed fields, SQL constraints, and server-side access logic[cite: 3, 19, 23]. |
| **Frontend & Views** | XML, QWeb, Owl (JS) | List/Form/Search views (`<list>`, `<form>`), view inheritance (`XPath`), actions, and menus[cite: 3, 19, 20, 30]. |
| **Security & Testing** | CSV ACL, Record Rules, `TransactionCase` | Model-level permissions (`ir.model.access.csv`), automated unit/integration tests, and manual UAT[cite: 12, 24, 31, 32]. |
| **Version Control** | Git & GitHub | Branch management, Pull Request reviews, and project documentation (`Markdown`)[cite: 38]. |

---

## 3. Business Processes

The system implements both standard integrated ERP workflows and custom internal asset management processes:

### 3.1. Purchase-to-Pay (P2P)
* **Workflow:** Request for Quotation (RFQ) $\rightarrow$ Purchase Order (PO) $\rightarrow$ Inventory Receipt $\rightarrow$ Vendor Bill $\rightarrow$ Payment[cite: 17, 18, 37].
* **Execution:** Procure goods (e.g., `P001` - USB Mouse) from vendor `SUP001`, validate incoming stock shipments to update `On Hand` inventory quantities, and match/post vendor bills for accounting reconciliation[cite: 13, 16, 17, 18].

### 3.2. Order-to-Cash (O2C)
* **Workflow:** CRM Opportunity $\rightarrow$ Sales Quotation $\rightarrow$ Sales Order (SO) $\rightarrow$ Inventory Delivery $\rightarrow$ Customer Invoice $\rightarrow$ Payment[cite: 18].
* **Execution:** Track customer leads (`CUS001`) in CRM, convert won opportunities into quotations, confirm Sales Orders, validate outgoing warehouse deliveries (deducting `On Hand` stock), and generate/post customer invoices based on delivered quantities[cite: 13, 16, 18].

### 3.3. Manufacturing (MRP - Optional)
* **Workflow:** Bill of Materials (BOM) $\rightarrow$ Manufacturing Order (MO) $\rightarrow$ Component Consumption & Finished Goods Receipt[cite: 14, 15, 18].
* **Execution:** Define multi-component BOMs (e.g., assembling `KIT-01` from `P001` and `P002`), execute production orders, automatically consume raw materials, and record finished products into warehouse stock[cite: 15, 18].

### 3.4. Custom Business Extensions
* **IT Lab Equipment Management (`lab_equipment`):** A standalone internal asset tracking module managing equipment categories and items with unique codes, automated total value computation (`quantity * unit_price`), status transitions (`Available`, `In Use`, `Maintenance`), and strict ACLs preventing unauthorized deletion by standard internal users[cite: 20, 22, 23, 24].
* **Sales Order Project Tracking (`lab_sale_extension`):** Extends the standard `sale.order` model via inheritance (`_inherit`) to add a non-duplicable `Internal Project Code` (`lab_project_code`) directly onto quotation and sales order forms[cite: 28, 29, 30].

---

## 4. Custom Modules

All custom developments are isolated inside the `addons/` directory without modifying the Odoo core codebase.

### 4.1. `lab_equipment` (IT Equipment Management)
* **Technical Name:** `lab_equipment` (`application: True`, `depends: ['base']`)
* **Models:**
  * `lab.equipment.category`: Manages equipment classifications (pre-seeded with *Computers*, *Network Devices*, and *Accessories* via `noupdate="1"` XML data).
  * `lab.equipment`: Tracks individual IT assets with unique codes, purchase dates, quantities, VND unit prices, and computed `total_value` (`quantity * unit_price`, stored in DB).
* **Key Features & Constraints:**
  * SQL-level `models.Constraint` enforcing unique equipment codes (`UNIQUE(code)`), positive quantities (`quantity > 0`), and non-negative unit prices (`unit_price >= 0`).
  * State workflow transitions (`Available` $\rightarrow$ `In Use` $\rightarrow$ `Maintenance`) with Odoo 19 `<list>` and `<form>` views, status badges, and search/group-by filters.
  * Soft-deletion via `active` archiving instead of permanent record deletion[cite: 20, 21, 22, 23, 24, 25, 26].

### 4.2. `lab_sale_extension` (Sales Order Project Tracking)
* **Technical Name:** `lab_sale_extension` (`application: False`, `depends: ['sale_management']`)
* **Inheritance:** Extends the existing `sale.order` model (`_inherit = 'sale.order'`) and `sale.view_order_form` via XPath.
* **Key Features:**
  * Adds an indexed `lab_project_code` (*Internal Project Code*) field right after `partner_id` on quotation and sales order forms.
  * Configured with `copy=False` so project codes are not inadvertently carried over when duplicating quotations[cite: 28, 29, 30].

---

## 5. Quick Start

### Prerequisites
* Docker Desktop (with WSL 2 backend enabled on Windows) and Git installed[cite: 4, 5].
* At least 8 GB RAM (16 GB recommended) and 15–25 GB free disk space[cite: 3].

### Installation & Setup
1. **Clone the repository and navigate to the project root:**
   ```bash
   git clone <your-repository-url>
   cd odoo-lab

   ---

 ## 6. Documentation

All technical specifications, system designs, testing records, and operational runbooks are organized inside the `docs/` directory to maintain traceability from business requirements to code and verification:

| Document | Purpose & Key Contents |
| :--- | :--- |
| **`docs/SRS.md`** | **Software Requirements Specification:** Defines business scope, functional requirements (`REQ-01` to `REQ-05` for `lab_equipment` and `lab_sale_extension`), validation rules, and non-functional constraints. |
| **`docs/SWD.md`** | **System & Software Design:** Illustrates the local Docker Compose deployment architecture (`web` + `db`), Entity-Relationship Diagrams (ERD), ORM model schemas, view inheritance (`XPath`), and state transition workflows. |
| **`docs/DATA_DICTIONARY.md`** | **Master Data Dictionary:** Standardizes naming conventions, SKU codes (`P001`, `P002`, `KIT-01`, `SV001`), partner IDs (`CUS001`, `SUP001`), units of measure, and UTF-8 CSV import templates. |
| **`docs/ROLE_MATRIX.md`** | **Role-Based Access Control (RBAC):** Maps internal operational roles (Salesperson, Purchase Officer, Warehouse Operator, Finance Officer, ERP Admin) to Odoo security groups, model ACLs (`ir.model.access.csv`), and record rules. |
| **`docs/TEST_PLAN.md`** | **Test Plan & Verification Report:** Documents manual UAT scenarios (`EQ-T01`–`T12`, `SO-T01`–`T03`, `OPS-T01`–`T02`), `TransactionCase` automated test execution logs, Pass/Fail statuses, and UI screenshots. |
| **`docs/DEPLOYMENT.md`** | **Deployment & Operations Guide:** Provides step-by-step instructions for environment setup, database/filestore ZIP backup & restore drills, troubleshooting common Docker/Odoo errors, and production readiness checklists[cite: 3, 12, 16, 17, 20, 30, 31, 32, 34, 35, 36, 38]. |

---

## 7. Security

Security controls are enforced across infrastructure, database, application access, and source code layers:

### 7.1. Secrets & Credential Isolation
* **Git Exclusion:** Sensitive configuration files (`.env`, `config/odoo.conf`) and database archives (`backups/`) are strictly excluded from version control via `.gitignore`. Only sanitized `.example` templates are committed.
* **Three-Tier Password Separation:** Distinct, strong credentials are enforced for:
  1. PostgreSQL database user (`ODOO_DB_PASSWORD`).
  2. Odoo Database Manager (`admin_passwd`).
  3. Individual ERP application user accounts.

### 7.2. Container & Network Hardening
* **Localhost Binding:** The Odoo web service is bound exclusively to `127.0.0.1:8069` (`"127.0.0.1:${ODOO_HTTP_PORT:-8069}:8069"`) to prevent accidental exposure to external or local area networks during lab development.
* **Internal Database Isolation:** The PostgreSQL container (`db`) does not publish port `5432` to the host machine and communicates with the Odoo container solely over Docker Compose's private internal network.
* **Production Readiness Note:** For production deployment, `list_db` must be set to `False`, database manager routes must be blocked behind an HTTPS reverse proxy (`proxy_mode=True`), and PostgreSQL roles must be separated into an admin role and a non-superuser application role.

### 7.3. Model Access Control (ACL) & Role Segregation
* **Custom Addon ACLs (`security/ir.model.access.csv`):**
  * **Internal Users (`base.group_user`):** Granted Read, Write, and Create permissions (`1,1,1,0`) on `lab.equipment` and `lab.equipment.category`. Permanent deletion (`perm_unlink`) is explicitly disabled (`0`) to preserve asset audit trails; users archive records (`active=False`) instead.
  * **Portal & Public Users:** Denied all access to `lab.equipment` models, verified via automated ORM unit tests (`AccessError`).
* **Least Privilege Principle:** Standard business users (Sales, Purchase, Warehouse, Finance) are assigned only their respective functional groups without administrative (`Settings`) privileges, and the administrator account is reserved strictly for system configuration.

### 7.4. Server-Side Data Integrity & Safe Coding
* **Database-Level Constraints:** Input validation is enforced at the PostgreSQL layer via Odoo 19 `models.Constraint` (`UNIQUE(code)`, `CHECK(quantity > 0)`, `CHECK(unit_price >= 0)`) rather than relying solely on UI attributes (`readonly`/`invisible`).
* **ORM-Only Execution:** All data operations execute through Odoo's ORM API to guarantee ACL/record rule enforcement. Raw SQL string concatenation and indiscriminate use of `.sudo()` are strictly prohibited[cite: 7, 8, 9, 10, 12, 20, 23, 24, 33, 34, 36].

---

## 7. Automated Testing

Automated unit and integration tests are implemented using Odoo's `TransactionCase` framework inside `addons/lab_equipment/tests/test_equipment.py` to verify business logic, computed fields, state transitions, and server-side security boundaries.

### 7.1. Test Coverage (`TestEquipment`)
* **Computed Field Verification (`test_total_value`):** Verifies that `total_value` is accurately calculated as `quantity * unit_price` on record creation (e.g., `3 * 12,000,000 = 36,000,000 VND`) and dynamically recomputed when `quantity` changes (`2 * 12,000,000 = 24,000,000 VND`).
* **Workflow State Transitions (`test_state_buttons`):** Validates state progression across `available` $\rightarrow$ `in_use` (`action_start_use`) $\rightarrow$ `maintenance` (`action_maintenance`) $\rightarrow$ `available` (`action_available`).
* **Internal User ACL Enforcement (`test_internal_cannot_delete`):** Confirms that standard internal users (`base.group_user`) can read equipment records but raise an `AccessError` when attempting permanent deletion (`unlink()`).
* **Portal User Isolation (`test_portal_cannot_read`):** Confirms that portal users (`base.group_portal`) are strictly blocked (`AccessError`) from reading `lab.equipment` records via the ORM.

### 7.2. Execution Instructions
> **Note:** Always run automated tests on a dedicated, isolated test database (`odoo_test` created without demo data) rather than the active operational database (`odoo_lab`).

1. **First-time test run (installing the module on `odoo_test`):**
   ```bash
   docker compose stop web
   docker compose run --rm web odoo -d odoo_test -i lab_equipment --test-enable --test-tags /lab_equipment --stop-after-init --no-http
   docker compose up -d web

---

## 8. Backup and Restore

Because Odoo stores relational metadata in PostgreSQL and binary attachments/assets in the local filestore (`odoo_data`), full system backups must capture both components synchronously.

### 8.1. Full Backup & Restore (ZIP Format via Database Manager)
1. **Create a Full Backup:**
   * Navigate to `http://localhost:8069/web/database/manager`.
   * Click **Backup** next to the target database (`odoo_lab`), enter the **Master Password** (`admin_passwd`), and select the **ZIP** format (bundles both the PostgreSQL dump and the filestore).
   * Store the generated `.zip` archive in the local `backups/` directory (excluded from Git via `.gitignore`) alongside the corresponding Git commit hash and Docker image digest.
2. **Verify via Restore Drill:**
   * Open `/web/database/manager` and click **Restore**.
   * Upload the `.zip` archive, enter the **Master Password**, and specify a **new database name** (e.g., `odoo_restore_test`)—never overwrite an active database directly.
   * Enable the **Neutralize** option when testing to prevent accidental outbound emails or external integrations, then verify that all ERP records, file attachments, and custom module versions match the source database.

### 8.2. Database-Only SQL Dump (CLI Inspection)
1. ** For quick schema or data inspection without the filestore, generate a custom-format PostgreSQL dump inside the container and copy it to the host:**
   
   ```bash
   docker compose exec -T db pg_dump -U odoo -d odoo_lab -Fc -f /tmp/odoo_lab.dump
   docker compose cp db:/tmp/odoo_lab.dump backups/odoo_lab.dump
   docker compose exec db rm /tmp/odoo_lab.dump

---

## 9. Testing Scope

Verification and validation activities are scoped strictly to a local, single-company **Odoo 19.0 Community** and **PostgreSQL 15** environment using simulated lab data (`ABC Trading & Manufacturing`).

### 9.1. In-Scope Verification
* **Infrastructure & Data Persistence (`OPS-T01`–`OPS-T02`):** Docker Compose container orchestration (`web` and `db`), named volume persistence across container restarts (`docker compose down` / `up -d` without `-v`), and full ZIP backup/restore verification including binary filestore attachments.
* **Standard ERP Integration Workflows:**
  * *Purchase-to-Pay (P2P):* RFQ $\rightarrow$ PO $\rightarrow$ Inventory Receipt (`10` units of `P001` at `100,000 VND`) $\rightarrow$ Vendor Bill.
  * *Order-to-Cash (O2C):* CRM Opportunity $\rightarrow$ Quotation $\rightarrow$ Sales Order (`3` units of `P001` at `150,000 VND`) $\rightarrow$ Delivery (remaining `On Hand` = `7`) $\rightarrow$ Customer Invoice.
  * *Manufacturing (Optional):* BOM consumption and production order execution (`KIT-01`).
* **Custom Addon Functionality & Security (`EQ-T01`–`EQ-T12`, `SO-T01`–`SO-T03`):**
  * Automated unit/integration testing via `TransactionCase` covering computed fields (`total_value`), workflow state transitions, and server-side ACL enforcement (`AccessError` on internal user `unlink()` and portal user `read()`).
  * Manual UAT covering SQL constraints (`UNIQUE(code)`, `CHECK(quantity > 0)`, `CHECK(unit_price >= 0)`), record archiving (`active=False`), module upgrade data retention (`noupdate="1"`), and Sales Order `lab_project_code` non-duplication (`copy=False`).

### 9.2. Out-of-Scope & Limitations
* **Enterprise-Only Features:** Proprietary Odoo Enterprise modules (such as Odoo Studio, advanced accounting reports, or Enterprise-only barcode/MRP features) are excluded from this Community edition lab.
* **Multi-Company & Department Isolation:** Security rules are validated under a single-company policy where all internal users (`base.group_user`) share visibility over equipment records; multi-company record rules (`company_id`) are not implemented.
* **Legal, Tax & Production Compliance:** Simulated tax rates (`0%` demo tax) and fiscal settings are for functional testing only and do not constitute Vietnamese accounting/e-invoice (`l10n_vn`) legal compliance or production hardening (e.g., HTTPS reverse proxy, high-concurrency worker tuning)[cite: 2, 18, 21, 31, 32, 33, 36, 40].

---

## 10. License

* **Custom Addons (`lab_equipment` & `lab_sale_extension`):** Released under the **GNU Lesser General Public License v3.0 (`LGPL-3`)** to remain compatible with the Odoo 19.0 Community core framework.
* **Odoo Core Platform:** Powered by **Odoo 19.0 Community Edition**, which is open-source software licensed under `LGPL-3`.
* **Third-Party Infrastructure:** Docker Desktop, PostgreSQL 15, and official container images are subject to their respective open-source and commercial terms of use[cite: 2, 4, 21, 29].
