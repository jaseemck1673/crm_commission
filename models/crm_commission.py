# -*- coding: utf-8 -*-
"""CRM commission main model python file"""

from odoo import models, fields, api



class CrmCommission(models.Model):
    """ CRM commission plans model"""
    _name = 'crm.commission'
    _description = 'commission plan for sales persons'

    name = fields.Char('Commission name', required=True)
    active = fields.Boolean(string="Active", default=True)
    from_date = fields.Date(string="From Date")
    to_date = fields.Date(string="To Date")
    commission_state = fields.Selection(string='Commission State', selection=[('draft','Draft'),('approved','Approved'),
                                                                              ('cancel','Canceled')])
    commission_type = fields.Selection(string='Commission Type', selection=[('product_wise', "Product Wise"),
                                                                            ('revenue_wise', "Revenue Wise")],
                                       required=True)
    revenue_wise_type = fields.Selection(selection=[('straight', "Straight"), ('graduated', "Graduated")],
                                         default='straight', string=" ")

    product_wise_ids = fields.One2many('crm.commission.product.wise', 'commission_id')
    revenue_wise_ids = fields.One2many('crm.commission.revenue.wise', 'commission_id')


    def action_approve(self):
        """Action for approval"""
        self.commission_state = 'approved'

    def action_cancel(self):
        """action for cancel"""
        self.commission_state = 'cancel'
    def action_draft(self):
        """action for to draft"""
        self.commission_state = 'draft'

