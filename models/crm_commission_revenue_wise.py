# -*- coding: utf-8 -*-
"""Mdel revenue wise"""

from odoo import models, fields


class CrmCommissionProductWise(models.Model):
    """Model to store the revenue wise commission plan"""
    _name = 'crm.commission.revenue.wise'
    _description = 'revenue wise commission plane model'

    sequence = fields.Integer(string='Sequence',default = 1)
    from_amount = fields.Float(string="From Amount")
    to_amount = fields.Float(string="To Amount")
    rate = fields.Float(string="Commission Rate(%)",required=True)
    commission_id = fields.Many2one('crm.commission',string='Commission Plane')


