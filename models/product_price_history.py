# -*- coding: utf-8 -*-
from odoo import models, fields

class ProductPriceHistory(models.Model):
    _name = 'product.price.history'
    _description = 'Product Price History'
    _order = 'datetime desc'

    product_tmpl_id = fields.Many2one('product.template', string='Product Template', ondelete='cascade', required=True, index=True)
    price = fields.Float(string='Price', required=True, digits='Product Price')
    datetime = fields.Datetime(string='Date', default=fields.Datetime.now, required=True, index=True)
