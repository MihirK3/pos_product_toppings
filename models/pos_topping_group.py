# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class PosToppingGroup(models.Model):
    _name = 'pos.topping.group'
    _description = 'POS Topping Group'
    _order = 'sequence, name'

    name = fields.Char(
        string='Group Name',
        required=True,
        translate=True,
        help="Name of the topping group (e.g., Cheese, Vegetables, Sauces)"
    )
    
    sequence = fields.Integer(
        string='Sequence',
        default=10,
        help="Order in which groups appear in POS"
    )
    
    topping_ids = fields.One2many(
        comodel_name='pos.topping',
        inverse_name='group_id',
        string='Toppings',
        help="Toppings in this group"
    )
    
    product_tmpl_ids = fields.Many2many(
        comodel_name='product.template',
        relation='product_template_topping_group_rel',
        column1='group_id',
        column2='product_tmpl_id',
        string='Products',
        help="Products that can use this topping group"
    )
    
    min_selection = fields.Integer(
        string='Minimum Selection',
        default=0,
        help="Minimum number of toppings that must be selected (0 = optional)"
    )
    
    max_selection = fields.Integer(
        string='Maximum Selection',
        default=0,
        help="Maximum number of toppings that can be selected (0 = unlimited)"
    )
    
    is_global = fields.Boolean(
        string='Global Topping Group',
        default=False,
        help="If checked, this group applies to entire orders, not individual products"
    )
    
    active = fields.Boolean(
        string='Active',
        default=True
    )
    
    topping_count = fields.Integer(
        string='Topping Count',
        compute='_compute_topping_count',
        store=True
    )
    
    product_count = fields.Integer(
        string='Product Count',
        compute='_compute_product_count',
        store=True
    )
    
    @api.depends('topping_ids')
    def _compute_topping_count(self):
        for group in self:
            group.topping_count = len(group.topping_ids)
    
    @api.depends('product_tmpl_ids')
    def _compute_product_count(self):
        for group in self:
            group.product_count = len(group.product_tmpl_ids)
    
    def action_view_toppings(self):
        """Open topping list for this group"""
        self.ensure_one()
        return {
            'name': _('Toppings in %s', self.name),
            'type': 'ir.actions.act_window',
            'res_model': 'pos.topping',
            'view_mode': 'tree,form',
            'domain': [('group_id', '=', self.id)],
            'context': {'default_group_id': self.id},
        }
    
    def action_view_products(self):
        """Open product list using this group"""
        self.ensure_one()
        return {
            'name': _('Products using %s', self.name),
            'type': 'ir.actions.act_window',
            'res_model': 'product.template',
            'view_mode': 'tree,form',
            'domain': [('id', 'in', self.product_tmpl_ids.ids)],
        }
