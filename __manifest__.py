# -*- coding: utf-8 -*-
{
    'name': 'POS Product Toppings & Modifiers',
    'version': '18.0.1.0.0',
    'category': 'Point of Sale',
    'summary': 'Add customizable toppings and modifiers to POS products',
    'description': """
POS Product Toppings & Modifiers
=================================
Features:
---------
* Multi-level topping groups for organized product customization
* Child-line architecture for clean order tracking
* Per-quantity pricing for toppings
* Global toppings for entire orders
* Mass assignment tools
* Kitchen receipt printing
* Full OWL/JavaScript POS integration

Perfect for restaurants, cafes, and food service businesses.
    """,
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'license': 'LGPL-3',
    'depends': [
        'point_of_sale',
        'product',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/pos_topping_group_views.xml',
        'views/pos_topping_views.xml',
        'views/product_template_views.xml',
        'views/pos_order_views.xml',
        'views/pos_topping_menus.xml',
        'wizard/mass_assign_topping_group_views.xml',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'pos_product_toppings/static/src/app/**/*',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}
