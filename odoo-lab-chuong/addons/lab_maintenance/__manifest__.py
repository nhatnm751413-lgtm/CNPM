{
    "name": "Lab Maintenance Request",
    "version": "19.0.1.0.0",
    "category": "Operations",
    "summary": "Equipment maintenance request workflow with approval",
    "depends": ["base", "lab_equipment"],
    "data": [
        "security/maintenance_security.xml",
        "security/ir.model.access.csv",
        "data/sequence_data.xml",
        "views/maintenance_views.xml",
    ],
    "installable": True,
    "application": True,
    "license": "LGPL-3",
}