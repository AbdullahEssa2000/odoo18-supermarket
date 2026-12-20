# -*- coding: utf-8 -*-

{
    'name': 'Supermarket Management',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Supermarket Management System',

    'description': """
        Supermarket Management System
        Built on Odoo 18 Community.
    """,

    'author': 'Abdullah Essa',

    'depends': [
    'base',
    'product',
    'point_of_sale',
    'stock',
    'purchase',
    'account',
    'hr_expense',
],

    'data': [
    'security/ir.model.access.csv',
    'views/views.xml',
    'views/templates.xml',
    'views/category_views.xml',
    'views/supermarket_menus.xml',
],

    'installable': True,
    'application': True,
}