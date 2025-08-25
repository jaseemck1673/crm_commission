# -*- coding: utf-8 -*-
"""Product wise model """
from odoo import models, fields, api


class CrmCommissionProductWise(models.Model):
    """Model for storing product and its commission rate """
    _name = 'crm.commission.product.wise'
    _description = 'Product wise commission plane model'

    product_id = fields.Many2one('product.product', string='Product ')
    product_category = fields.Char(string='Category')
    product_unit_price = fields.Float(string='Unit Price',compute='_compute_unit_price')
    commission_rate = fields.Integer(string='Commission Rate')
    commission_amount = fields.Float(string='Maximum Commission Amount')
    commission_id = fields.Many2one('crm.commission',string='Commission_id')

    #compute methods
    @api.depends('product_id')
    def _compute_unit_price(self):
        """get unit price from product.product model"""
        for record in self:
            record.product_unit_price = record.product_id.list_price