# -*- coding: utf-8 -*-
{
    'name': "Training Odoo",

    'summary': """
        Modul ini berfungsi untuk mempraktekan technical documentation pada website resmi odoo.com. Sebagian hal yang akan dipelajari adalah :
        - ORM
        - Berbagai View
        - Report
        - Wizard
        - Dll""",

    'description': """
        Long description of module's purpose
    """,

    'author': "PT. Mitra Integrasi Informatika",
    'website': "https://www.mitraintegrasi.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/16.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/views.xml',
        'views/partner_view.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'application': True,
}
