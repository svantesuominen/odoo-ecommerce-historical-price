# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from datetime import datetime, timedelta

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    lowest_price_30_days = fields.Float(
        string='Lowest Price (Last 30 Days)',
        compute='_compute_lowest_price_30_days',
        digits='Product Price',
        help='The lowest price this product has been offered at in the last 30 days.'
    )
    price_history_ids = fields.One2many(
        'product.price.history', 'product_tmpl_id',
        string='Price History'
    )

    @api.depends('list_price')
    def _compute_lowest_price_30_days(self):
        date_30_days_ago = fields.Datetime.now() - timedelta(days=30)
        for product in self:
            # Search for the lowest price in history within the last 30 days
            history = self.env['product.price.history'].search([
                ('product_tmpl_id', '=', product.id),
                ('datetime', '>=', date_30_days_ago)
            ], order='price asc', limit=1)
            
            if history:
                product.lowest_price_30_days = history.price
            else:
                # If no history, use the current price
                product.lowest_price_30_days = product.list_price

    @api.model_create_multi
    def create(self, vals_list):
        products = super(ProductTemplate, self).create(vals_list)
        for product in products:
            if product.list_price:
                self.env['product.price.history'].create({
                    'product_tmpl_id': product.id,
                    'price': product.list_price,
                    'datetime': fields.Datetime.now(),
                })
        return products

    def write(self, vals):
        # Determine which products had their list_price changed
        if 'list_price' in vals:
            for product in self:
                # Record the old price before it's gone? 
                # Actually, Odoo records the NEW value in history usually.
                # But to track the lowest in 30 days, we need to know what prices were offered.
                pass
        
        res = super(ProductTemplate, self).write(vals)
        
        if 'list_price' in vals:
            for product in self:
                self.env['product.price.history'].create({
                    'product_tmpl_id': product.id,
                    'price': product.list_price,
                    'datetime': fields.Datetime.now(),
                })
        return res
