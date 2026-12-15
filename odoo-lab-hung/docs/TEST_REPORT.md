\# Lab 7 – Automated Test Report



\## 1. Test Environment

\- ERP: Odoo 19.0

\- Database: `odoo\_lab`

\- Custom Module: `lab\_maintenance`

\- Test Framework: Odoo TransactionCase

\- Execution: Docker Compose



\## 2. Test Results



| No. | Test Case | Expected Result | Actual Result | Status |

|---|---|---|---|---|

| 1 | Direct state modification | AccessError | AccessError raised | PASS |

| 2 | Create request with approved state | AccessError | AccessError raised | PASS |

| 3 | Edit after submission | UserError | UserError raised | PASS |

| 4 | Invalid state transition | UserError | UserError raised | PASS |

| 5 | Staff approval/rejection | AccessError | AccessError raised | PASS |

| 6 | Valid submit and approve | Approved | Approved | PASS |

| 7 | Valid submit and reject | Rejected | Rejected | PASS |



\## 3. Execution Summary



\- Tests executed: 7

\- Failed: 0

\- Errors: 0

\- Test execution time: 1.03 seconds

\- Overall result: PASS



\## 4. Evidence



The test execution log confirms:



`0 failed, 0 error(s) of 7 tests when loading database 'odoo\_lab'`



\## 5. Conclusion



All seven automated approval workflow tests passed. The tests verified valid approval and rejection workflows, role-based authorization, state transition restrictions, and protection against unauthorized record modifications.

## 6. Backup and Restore Verification

- Source database: `odoo_lab`
- Restored database: `odoo_lab_restore_test`
- Database tables restored: 749
- Attachment records: 886
- Unique stored files: 689
- Filestore files restored: 689
- Missing referenced files: 0
- Odoo initialization: Successful (exit code 0)

Result: PASS

The database and filestore were restored to a separate test
database. All 689 unique file references were verified to exist
in the restored filestore. No missing referenced files were found.

Backup files are stored locally in `backups/` and excluded
from Git tracking.

