# -*- coding: utf-8 -*-
"""Sale order """
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    """Inherited model of sale.order"""
    _inherit = 'sale.order'

    commission_id = fields.Many2one('crm.commission')
    commission_amount_order = fields.Float('Commission Amount', default=0,
                                           compute='_compute_commission')

    # compute methode
    def _compute_commission(self):
        """Function for computing commission amount"""
        self.commission_amount_order = 0
        commission_plan = self.user_id.commission_id
        today = fields.Date.today()
        if commission_plan and self.state == 'sale':
            if today >= commission_plan.from_date and today <= commission_plan.to_date and commission_plan.commission_state == 'approved':
                self.commission_amount(commission_plan)

    @api.constrains('order_line')
    def _check_exist_product(self):
        """ Check duplication of product in sale order"""
        product_in_lines = self.mapped('order_line.product_id')
        line_count = len(self.order_line.filtered(lambda pro: pro.product_id in product_in_lines))
        if line_count > 1:
            raise ValidationError('duplication of selected products.')

    # Business method
    def commission_amount(self, vals):
        """Commission calculation based on the commission type"""
        if vals.commission_type == 'product_wise':
            for prod in self.order_line.mapped('product_id'):
                commission_line = vals.product_wise_ids.filtered(lambda x: x.product_id.id == prod.id)
                order_line = self.order_line.filtered(lambda x: x.product_id.id == prod.id)
                self.commission_amount_order = self.commission_amount_order + order_line.product_uom_qty * commission_line.commission_amount
        elif vals.commission_type == 'revenue_wise':
            if vals.revenue_wise_type == 'graduated':
                total_amount = self.amount_untaxed
                for plan in vals.revenue_wise_ids:
                    if total_amount > plan.to_amount and plan.to_amount != 0:
                        total_amount = total_amount - plan.to_amount
                        self.commission_amount_order = self.commission_amount_order + plan.to_amount * (
                                plan.rate / 100)
                    elif total_amount < plan.to_amount or total_amount > plan.to_amount:
                        self.commission_amount_order = self.commission_amount_order + total_amount * (
                                plan.rate / 100)
                    else:
                        pass
            else:
                commission_line = vals.revenue_wise_ids.filtered(lambda
                                                                     x: x.from_amount < self.amount_untaxed and x.to_amount >= self.amount_untaxed or self.amount_untaxed > x.from_amount and x.from_amount > x.to_amount)
                self.commission_amount_order = self.amount_untaxed * (commission_line.rate / 100)
        else:
            pass
        data = {'order_id': self.id, 'sequence': self.name, 'user_id': self.user_id.id, 'plan_name': vals.id,
                'plan_type': vals.commission_type, 'amount': self.commission_amount_order}
        self.commission_list_add(data)

    def commission_list_add(self, data):
        """Function for entering data into the commissin.line.list"""
        vals = self.env['crm.commission.list'].search([
            ('order_id', '=', self.id)
        ])
        if vals:
            vals.write({
                'commission_amount': data['amount']
            })
        else:
            if self.commission_amount_order > 0:
                self.env['crm.commission.list'].create({
                    'name': data['sequence'],
                    'order_id': data['order_id'],
                    'user_id': data['user_id'],
                    'plan_name': data['plan_name'],
                    'plan_type': data['plan_type'],
                    'commission_amount': data['amount']
                })
