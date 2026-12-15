# Deployment Guide

## 1. Environment

| Component | Version |
|---|---|
| Operating System | Windows 11 |
| Docker Desktop | 4.102.0 |
| Docker Engine | 29.10.1 |
| Docker Compose | 5.8.1 |
| Odoo | 19.0 Community |
| PostgreSQL | 15 |

Image tags are defined in compose.yaml.
Exact image digests should be recorded before final submission.

## 2. Project Structure

- compose.yaml: container configuration.
- .env.example: environment variable template.
- config/odoo.conf.example: Odoo configuration template.
- addons/: custom Odoo modules.
- docs/: documentation and test evidence.
- backups/: local backup files, excluded from Git.

## 3. Initial Configuration

Copy the configuration templates:

```powershell
Copy-Item .env.example .env
Copy-Item config/odoo.conf.example config/odoo.conf
```

Configure the database password and Odoo master password.
Do not reuse example passwords or commit private configuration.

## 4. Start Services

```powershell
docker compose up -d
docker compose ps
```

Open http://localhost:8069.

Create the main database and install:

- CRM
- Sales
- Purchase
- Inventory
- Invoicing
- Contacts

## 5. Install Custom Modules

Enable developer mode and update the Apps List.

Install the modules:

1. Lab Equipment.
2. Lab Sales Extension.
3. Lab Maintenance.

Disable the Apps filter if a technical module is not visible.

Assign Maintenance Employee and Maintenance Manager groups
to the appropriate internal users.

## 6. Stop and Restart

```powershell
docker compose stop
docker compose up -d
```

Named volumes preserve the database and Odoo filestore.

Do not use docker compose down -v for routine shutdown.

## 7. Upgrade a Custom Module

Example:

```powershell
docker compose stop web
docker compose run --rm -T web odoo -d odoo_lab -u lab_maintenance --stop-after-init --no-http
docker compose up -d
```

Create a backup before upgrading modules.

## 8. Backup and Recovery

Open http://localhost:8069/web/database/manager.

Use Backup to export a ZIP archive containing the database
and filestore.

Use Restore Database to restore the archive into a separate
database for recovery verification.

Never overwrite the main database during recovery testing.

Backup and restore acceptance results are recorded separately
after the recovery test has been performed.

## 9. Security

- HTTP port is bound to localhost.
- Passwords are stored outside version-controlled files.
- Database backups are excluded from Git.
- This configuration is intended for laboratory use.

Production deployment requires additional security,
monitoring, TLS and operational controls.

## 10. Verified Docker Image Digests

Recorded on 2026-12-13.

Odoo 19.0:

```text
odoo@sha256:bbd1adfd309c51fe0f37bb5393cd7af7daf4b0618abffefea7809659a33d73a0
```

PostgreSQL 15:

```text
postgres@sha256:868b5ee219026c0f34c99d696d4494ccb3705cf1a18bed1e0b9de64d9c011ccd
```

These digests identify the Docker images used during
laboratory verification. The Compose configuration
continues to use version tags.

## 11. Recovery Verification

- Source database: odoo_lab
- Restored database: odoo_lab_restore
- Backup format: ZIP including database and filestore
- Backup file: backups/odoo_lab_final.zip
- Persistence verification: PASS
- Database restoration: PASS
- Attachment recovery: PASS

Backup files are stored locally and excluded from Git.
