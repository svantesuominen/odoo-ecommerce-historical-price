# -*- coding: utf-8 -*-
from odoo import api, SUPERUSER_ID, fields

def post_init_hook(env):
    """ Record initial prices for all products upon module installation. """
    products = env['product.template'].search([('list_price', '>', 0)])
    history_vals = []
    now = fields.Datetime.now()
    for product in products:
        history_vals.append({
            'product_tmpl_id': product.id,
            'price': product.list_price,
            'datetime': now,
        })
    if history_vals:
        env['product.price.history'].create(history_vals)
