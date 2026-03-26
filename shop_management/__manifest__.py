{
    'name': 'Shop Management',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Manage shops with basic details',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/shop_views.xml',
        'views/shop_menu.xml',
    ],
    'installable': True,
    'application': True,
}
