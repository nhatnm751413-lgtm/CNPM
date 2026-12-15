# Odoo Laboratory

A Docker-based Odoo 19 Community development environment with three custom addons:

- **Lab Equipment** (`lab_equipment`): manages equipment categories and equipment records.
- **Lab Sales Extension** (`lab_sale_extension`): adds an internal project code to sales orders.
- **Lab Equipment Approval Workflow** (`lab_maintenance`): manages equipment purchase requests with a role-based approval workflow.

## 1. Requirements

- Docker Desktop with Docker Compose support
- Git
- A web browser

## 2. Project Structure

```text
odoo-lab-hung/
├── addons/
│   ├── lab_equipment/
│   ├── lab_maintenance/
│   └── lab_sale_extension/
├── backups/
├── config/
│   ├── odoo.conf.example
│   └── odoo.conf
├── docs/
│   └── TEST_REPORT.md
├── .env.example
├── .env
├── .gitignore
├── compose.yaml
└── README.md
```

Note: `.env` and `config/odoo.conf` are local files and must not be committed to GitHub.

## 3. Installation and Setup

Run the following commands in Windows PowerShell from the project directory.

### Step 1: Configure environment variables

```powershell
Copy-Item .env.example .env
```

Edit `.env` and configure a strong, unique value for `ODOO_DB_PASSWORD`.

### Step 2: Configure Odoo

```powershell
Copy-Item config/odoo.conf.example config/odoo.conf
```

Edit `config/odoo.conf` and configure a unique master password using `admin_passwd`.

Do not share or commit this file.

### Step 3: Start Docker services

```powershell
docker compose up -d
```

### Step 4: Access Odoo

Open:

http://localhost:8069

Complete the database setup through the Odoo interface.

## 4. Docker Compose Commands

| Purpose | Command |
|---|---|
| Start services | `docker compose up -d` |
| Check service status | `docker compose ps` |
| View Odoo logs | `docker compose logs -f web` |
| View database logs | `docker compose logs -f db` |
| Stop services | `docker compose stop` |
| Resume services | `docker compose start` |
| Remove containers and network | `docker compose down` |

The project uses named Docker volumes for PostgreSQL and Odoo data. Avoid `docker compose down -v` unless you intentionally want to delete those volumes.

## 5. Custom Odoo Modules

### 5.1 Lab Equipment

Technical name: `lab_equipment`

Purpose:
- Manage equipment categories.
- Manage equipment records.
- Provide access permissions through Odoo security configuration.

### 5.2 Lab Sales Extension

Technical name: `lab_sale_extension`

Purpose:
- Extend the Sales Order model.
- Add an internal project code to sales orders.
- Integrate the custom field into the sales order interface.

### 5.3 Lab Equipment Approval Workflow

Technical name: `lab_maintenance`

Display name: `Lab Equipment Approval Workflow`

Purpose:
- Create equipment purchase requests.
- Submit requests for approval.
- Allow authorized managers to approve or reject submitted requests.
- Restrict unauthorized state changes through server-side validation.
- Prevent editing requests after submission.
- Enforce role-based access control.

Workflow:

```text
Draft → Submitted → Approved
                   → Rejected
```

The module uses the following security groups:
- Equipment Approval User
- Equipment Approval Manager

Both modules are located in `addons/` and mounted into the Odoo container at `/mnt/extra-addons`.

To install a module:
1. Open Odoo.
2. Enable Developer Mode if necessary.
3. Open Apps.
4. Update the Apps List.
5. Search for the module display name or technical name.
6. Install the required module.

After changing addon code, upgrade the corresponding module and verify the changes in the target database.

## 6. Automated Testing

The approval workflow uses Odoo's `TransactionCase` testing framework.

Database used for verification: `odoo_lab`

Run the following command for a fresh module installation and test execution:

```powershell
docker compose run --rm web odoo -d odoo_lab -i lab_maintenance --test-enable --stop-after-init --log-level=test
```

For subsequent test runs after the module has already been installed, use:

```powershell
docker compose run --rm web odoo -d odoo_lab -u lab_maintenance --test-enable --stop-after-init --log-level=test
```

The approval workflow tests cover:
- Valid submission and approval.
- Valid submission and rejection.
- Staff authorization restrictions.
- Invalid state transitions.
- Prevention of direct state modification.
- Prevention of creating requests in an approved state.
- Prevention of editing requests after submission.

### Verified Test Result

Odoo 19.0 automated test execution:

| Metric | Result |
|---|---:|
| Tests executed | 7 |
| Failed | 0 |
| Errors | 0 |
| Execution time | 1.03 seconds |
| Overall result | PASS |

Detailed results are documented in `docs/TEST_REPORT.md`.

## 7. Configuration and Security

- Keep `.env` and `config/odoo.conf` local.
- Commit `.env.example` and `config/odoo.conf.example` with placeholder values only.
- Do not upload passwords, database dumps, or confidential information.
- Rotate credentials immediately if they are exposed.
- Removing a secret from the latest commit does not remove it from previous Git history.

## 8. Backup and Restore

Back up both:
- The PostgreSQL database.
- The Odoo filestore containing uploaded attachments.

Store backups securely outside version control.

After creating a backup, perform a restore in a separate test environment and verify that the database and attachments are available.

Record actual backup and restore procedures and results in the project documentation.

## 9. Testing Scope

The project should be evaluated through:

- Module installation tests.
- Equipment management functional tests.
- Sales Order extension tests.
- Approval workflow tests.
- Access control and permission tests.
- Regression tests for standard Odoo Sales functions.
- Backup and restore verification.

Test results must be recorded based on actual execution. No test is considered passed until it has been performed and verified.

## 10. License

The custom addons declare the LGPL-3 license in their Odoo manifests. Check the license terms of Odoo and third-party dependencies separately.
