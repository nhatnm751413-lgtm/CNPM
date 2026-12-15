# Odoo Laboratory

A Docker-based Odoo 19 Community development environment with two custom addons:

- **Lab Equipment** (`lab_equipment`): manages equipment categories and equipment records.
- **Lab Sales Extension** (`lab_sale_extension`): adds an internal project code to sales orders.

## 1. Requirements

- Docker Desktop with Docker Compose support
- Git
- A web browser

## 2. Project Structure

```text
odoo-lab-hung/
├── addons/
│   ├── lab_equipment/
│   └── lab_sale_extension/
├── backups/
├── config/
│   ├── odoo.conf.example
│   └── odoo.conf
├── .env.example
├── .env
├── .gitignore
├── compose.yaml
└── README.md
```

Note: `.env` and `config/odoo.conf` are local files and must not be committed to GitHub.

## 3. Installation and Setup

Run the following commands in Windows PowerShell from the `odoo-lab-hung` directory.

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

Open the following address in your browser:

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

Both modules are located in `addons/` and mounted into the Odoo container at `/mnt/extra-addons`.

To install the modules:
1. Open Odoo.
2. Enable Developer Mode if necessary.
3. Open Apps.
4. Update the Apps List.
5. Search for the module name.
6. Install the required module.

After changing addon code, upgrade the corresponding module and verify the changes in the target database.

## 6. Configuration and Security

- Keep `.env` and `config/odoo.conf` local.
- Commit `.env.example` and `config/odoo.conf.example` with placeholder values only.
- Do not upload passwords, database dumps, or confidential information.
- Rotate credentials immediately if they are exposed.
- Removing a secret from the latest commit does not remove it from previous Git history.

## 7. Backup and Restore

Back up both:
- The PostgreSQL database.
- The Odoo filestore containing uploaded attachments.

Store backups securely outside version control.

After creating a backup, perform a restore in a separate test environment and verify that the database and attachments are available.

Record actual backup and restore procedures and results in the project documentation.

## 8. Testing

The project should be evaluated through:

- Module installation tests.
- Equipment management functional tests.
- Sales Order extension tests.
- Access control and permission tests.
- Regression tests for standard Odoo Sales functions.
- Backup and restore verification.

Test results must be recorded based on actual execution. No test is considered passed until it has been performed and verified.

## 9. License

The custom addons declare the LGPL-3 license in their Odoo manifests. Check the license terms of Odoo and third-party dependencies separately.
