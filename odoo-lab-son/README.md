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
