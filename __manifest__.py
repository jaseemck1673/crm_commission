
{
    'name': "CRM Commission",
    'version': "18.0.1.1",
    'category': "Bussiness",
    'depends': ['base', 'sale'],
    'license': "LGPL-3",
    'sequence': 2,
    'data': ["security/ir.model.access.csv",
             "views/crm_commission_view.xml",
             "views/sle_order_form_inherit.xml",
             "views/sale_team_form_view.xml",
             "views/crm_commission_list_view.xml",
             "views/crm_commission_menu.xml"
             ],
    'application': True,
    'auto_install': True,
    'installabe': True
}
