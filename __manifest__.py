# -*- coding: utf-8 -*-
{
    'name': 'eCommerce Historical Price Display',
    'version': '19.0.1.0.0',
    'category': 'Website/Website',
    'summary': 'Display lowest price within previous 30 days on eCommerce product page',
    'description': """
        This module adds functionality to track and display the lowest price
        within the previous 30 days on the eCommerce product page.
        
        Features:
        - Automatic price history tracking
        - Display lowest 30-day price on product page
        - Compliant with EU price transparency regulations
    """,
    'author': 'Antigravity / Svante',
    'depends': ['website_sale', 'product'],
    'data': [
        'security/ir.model.access.csv',
        'views/product_price_history_views.xml',
        'views/website_sale_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'ecommerce_historical_price/static/src/css/historical_price.css',
        ],
    },
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
    'post_init_hook': 'post_init_hook',
}
