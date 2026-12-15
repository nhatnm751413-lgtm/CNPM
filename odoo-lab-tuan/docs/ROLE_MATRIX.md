# Role Matrix

## 1. Equipment Permissions

| Operation | Internal User | Maintenance Employee | Maintenance Manager | Portal |
|---|---|---|---|---|
| Read equipment | Yes | Yes | Yes | No |
| Create equipment | Yes | Yes | Yes | No |
| Edit equipment | Yes | Yes | Yes | No |
| Archive equipment | Conditional | Conditional | Conditional | No |
| Delete equipment | No | No | No | No |
| View maintenance history | No | Own requests | All requests | No |
| Set Maintenance directly | No | No | No | No |

Equipment with active maintenance cannot be archived
or have its quantity changed.

## 2. Maintenance Permissions

| Operation | Internal User without Maintenance Group | Employee | Manager | Portal |
|---|---|---|---|---|
| Create own request | No | Yes | Yes | No |
| Read own request | No | Yes | Yes | No |
| Read other requests | No | No | Yes | No |
| Edit own draft | No | Yes | Yes | No |
| Submit own request | No | Yes | Yes | No |
| Approve another request | No | No | Yes | No |
| Approve own request | No | No | No | No |
| Reject submitted request | No | No | Yes | No |
| Start approved maintenance | No | No | Yes | No |
| Complete maintenance | No | No | Yes | No |
| Delete maintenance history | No | No | No | No |

## 3. Security Implementation

- ACL permissions restrict model operations.
- Record rules restrict record visibility.
- Python methods enforce workflow authorization.
- Managers inherit Maintenance Employee permissions.
- Portal users receive no custom module access.
- UI button visibility is not the only security mechanism.

## 4. Administration

System administrators configure applications and user groups.
Trusted system and database administrators are outside the
normal business authorization boundary.

Standard ERP permissions follow the configured Odoo groups.
