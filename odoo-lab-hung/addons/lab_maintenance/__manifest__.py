{
    'name': 'Lab Equipment Approval Workflow',
    'version': '19.0.1.0.0',
    'summary': 'Approval workflow (Draft -> Submitted -> Approved/Rejected) with server-side security',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/equipment_request_views.xml',
    ],
    'installable': True,
    'application': False,
}
