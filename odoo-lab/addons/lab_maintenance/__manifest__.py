{
    'name': 'Lab Maintenance',
    'version': '19.0.1.0.0',
    'summary': 'Equipment maintenance approval workflow',
    'description': """
        Lab Maintenance provides an equipment maintenance
        request and approval workflow.

        Features:
        - Maintenance request management
        - Employee and manager access control
        - Approval and rejection workflow
        - Equipment status synchronization
        - Maintenance history tracking
        - Workflow timestamps
        - Search, filters and grouping
    """,
    'author': 'Truong Anh Tuan',
    'category': 'Operations',
    'license': 'LGPL-3',
    'depends': [
        'lab_equipment',
    ],
    'data': [
        'security/maintenance_security.xml',
        'security/ir.model.access.csv',
        'data/maintenance_sequence.xml',
        'wizard/maintenance_reject_wizard_views.xml',
        'views/maintenance_request_views.xml',
        'views/equipment_views.xml',
        'views/maintenance_menus.xml',
    ],
    'application': True,
    'installable': True,
    'auto_install': False,
}
