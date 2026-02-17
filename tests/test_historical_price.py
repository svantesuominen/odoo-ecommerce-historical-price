# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase
from odoo.fields import Datetime
from datetime import timedelta

class TestHistoricalPrice(TransactionCase):

    def setUp(self):
        super(TestHistoricalPrice, self).setUp()
        self.ProductTemplate = self.env['product.template']
        self.PriceHistory = self.env['product.price.history']

    def test_price_history_tracking(self):
        """ Test that price changes are tracked correctly """
        # 1. Create product
        product = self.ProductTemplate.create({
            'name': 'Test Product',
            'list_price': 100.0,
        })
        
        # Check if initial history was created
        history = self.PriceHistory.search([('product_tmpl_id', '=', product.id)])
        self.assertEqual(len(history), 1, "Should have one history entry after creation")
        self.assertEqual(history.price, 100.0)

        # 2. Update price
        product.write({'list_price': 80.0})
        history = self.PriceHistory.search([('product_tmpl_id', '=', product.id)], order='datetime desc')
        self.assertEqual(len(history), 2, "Should have two history entries after update")
        self.assertEqual(history[0].price, 80.0)
        self.assertEqual(history[1].price, 100.0)

    def test_lowest_price_computation(self):
        """ Test lowest price in 30 days computation """
        product = self.ProductTemplate.create({
            'name': 'Computing Product',
            'list_price': 100.0,
        })
        
        # Add history entries manually to simulate time
        now = Datetime.now()
        
        # 40 days ago - should be ignored
        self.PriceHistory.create({
            'product_tmpl_id': product.id,
            'price': 50.0,
            'datetime': now - timedelta(days=40)
        })
        
        # 20 days ago - should be counted
        self.PriceHistory.create({
            'product_tmpl_id': product.id,
            'price': 70.0,
            'datetime': now - timedelta(days=20)
        })
        
        # 10 days ago - should be counted
        self.PriceHistory.create({
            'product_tmpl_id': product.id,
            'price': 60.0,
            'datetime': now - timedelta(days=10)
        })

        product._compute_lowest_price_30_days()
        self.assertEqual(product.lowest_price_30_days, 60.0, "Lowest price in last 30 days should be 60.0 (70.0 vs 60.0 vs current 100.0)")

        # 3. Change current price to even lower
        product.write({'list_price': 40.0})
        # Note: write() adds a history entry for 40.0 as well
        product._compute_lowest_price_30_days()
        self.assertEqual(product.lowest_price_30_days, 40.0, "Lowest price should now be 40.0")
