# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    has_toppings = fields.Boolean(
        string='Has Toppings',
        default=False,
        help="If checked, this product supports topping selection in POS"
    )
    
    topping_group_ids = fields.Many2many(
        comodel_name='pos.topping.group',
        relation='product_template_topping_group_rel',
        column1='product_tmpl_id',
        column2='group_id',
        string='Topping Groups',
        help="Available topping groups for this product"
    )
    
    topping_group_count = fields.Integer(
        string='Topping Groups',
        compute='_compute_topping_group_count',
        store=True
    )
    
    @api.depends('topping_group_ids')
    def _compute_topping_group_count(self):
        for product in self:
            product.topping_group_count = len(product.topping_group_ids)
    
    @api.onchange('has_toppings')
    def _onchange_has_toppings(self):
        """Clear topping groups if has_toppings is unchecked"""
        if not self.has_toppings:
            self.topping_group_ids = [(5, 0, 0)]
    
    def action_view_topping_groups(self):
        """Open topping groups for this product"""
        self.ensure_one()
        return {
            'name': _('Topping Groups for %s', self.name),
            'type': 'ir.actions.act_window',
            'res_model': 'pos.topping.group',
            'view_mode': 'tree,form',
            'domain': [('id', 'in', self.topping_group_ids.ids)],
            'context': {'default_product_tmpl_ids': [(6, 0, [self.id])]},
        }
    
    def write(self, vals):
        """Sync topping groups with variants"""
        result = super().write(vals)
        if 'topping_group_ids' in vals or 'has_toppings' in vals:
            self._sync_variants_topping_data()
        return result
    
    def _sync_variants_topping_data(self):
        """Ensure product variants have same topping settings"""
        for template in self:
            template.product_variant_ids.write({
                'has_toppings': template.has_toppings,
            })


class ProductProduct(models.Model):
    _inherit = 'product.product'

    has_toppings = fields.Boolean(
        string='Has Toppings',
        related='product_tmpl_id.has_toppings',
        store=True,
        readonly=True
    )
    
    def get_topping_groups(self):
        """Get topping groups for POS (returns list of dicts)"""
        self.ensure_one()
        if not self.has_toppings:
            return []
        
        groups_data = []
        for group in self.product_tmpl_id.topping_group_ids.filtered(lambda g: g.active and not g.is_global):
            toppings_data = []
            for topping in group.topping_ids.filtered(lambda t: t.active):
                toppings_data.append({
                    'id': topping.id,
                    'name': topping.name,
                    'product_id': topping.product_id.id,
                    'price': topping.price,
                    'is_default': topping.is_default,
                    'sequence': topping.sequence,
                })
            
            if toppings_data:
                groups_data.append({
                    'id': group.id,
                    'name': group.name,
                    'sequence': group.sequence,
                    'min_selection': group.min_selection,
                    'max_selection': group.max_selection,
                    'toppings': toppings_data,
                })
        
        return sorted(groups_data, key=lambda x: x['sequence'])
