# -*- coding: utf-8 -*-
"""python file for inherited crm.team and res.users"""

from odoo import models, fields


class CrmTeam(models.Model):
    """Inherited model of crm.team"""
    _inherit = 'crm.team'

    commission_id = fields.Many2one('crm.commission', string='Commission Plan')


class User(models.Model):
    """Inherited model of res.users"""
    _inherit = 'res.users'

    commission_id = fields.Many2one('crm.commission', string='Commission Plan')
