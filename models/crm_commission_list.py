# -*- coding: utf-8 -*-
"""CRM commission list model python file"""

from odoo import models, fields

class CrmCommissionList(models.Model):
    """To model to store sales person and commission occur per order"""
    _name = 'crm.commission.list'
    _description = 'list commission of sales persons'

    name = fields.Text('Sequence Number')
    order_id = fields.Many2one('sale.order','Sale Order')
    user_id = fields.Many2one('res.users','Sales Person')
    plan_name = fields.Many2one('crm.commission','Plan name')
    plan_type = fields.Char(string='Type')
    commission_amount = fields.Float('Commission Amount')


    def action_order(self):
        """action to direct sale order"""
        action = {
            'type': 'ir.actions.act_window',
            'name': 'Sale order',
            'views': [(False, 'form')],
            'view_mode': 'form',
            'res_model': 'sale.order',
            'res_id':self.order_id.id,
            'domain': [('id', '=', self.order_id.id)],
        }
        return action
