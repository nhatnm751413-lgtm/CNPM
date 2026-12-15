{
    'name': 'Lab Equipment',
    'version': '19.0.1.0.0',
    'category': 'Operations',
    'summary': 'Quản lý thiết bị và quy trình phê duyệt yêu cầu mua',
    'author': 'Lab ERP',
    'depends': ['base'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/category_data.xml',
        'views/equipment_views.xml',
        'views/equipment_request_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
