# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class MassAssignToppingGroup(models.TransientModel):
    _name = 'mass.assign.topping.group'
    _description = 'Mass Assign Topping Groups to Products'

    action_type = fields.Selection([
        ('add', 'Add Groups'),
        ('replace', 'Replace Groups'),
        ('remove', 'Remove Groups'),
    ], string='Action', required=True, default='add',
       help="Add: Add groups to existing groups\n"
            "Replace: Replace all groups with selected ones\n"
            "Remove: Remove selected groups")
    
    topping_group_ids = fields.Many2many(
        comodel_name='pos.topping.group',
        string='Topping Groups',
        required=True,
        help="Groups to add, replace, or remove"
    )
    
    enable_toppings = fields.Boolean(
        string='Enable Toppings',
        default=True,
        help="Set 'Has Toppings' to True on selected products"
    )
    
    product_count = fields.Integer(
        string='Selected Products',
        compute='_compute_product_count'
    )
    
    @api.depends_context('active_ids')
    def _compute_product_count(self):
        for wizard in self:
            wizard.product_count = len(self.env.context.get('active_ids', []))
    
    def action_apply(self):
        """Apply the mass assignment"""
        self.ensure_one()
        
        active_ids = self.env.context.get('active_ids', [])
        if not active_ids:
            raise UserError(_('Please select at least one product.'))
        
        products = self.env['product.template'].browse(active_ids)
        
        if self.action_type == 'add':
            for product in products:
                product.write({
                    'has_toppings': self.enable_toppings,
                    'topping_group_ids': [(4, group.id) for group in self.topping_group_ids],
                })
        
        elif self.action_type == 'replace':
            products.write({
                'has_toppings': self.enable_toppings,
                'topping_group_ids': [(6, 0, self.topping_group_ids.ids)],
            })
        
        elif self.action_type == 'remove':
            for product in products:
                product.write({
                    'topping_group_ids': [(3, group.id) for group in self.topping_group_ids],
                })
                # If no groups left, disable toppings
                if not product.topping_group_ids:
                    product.has_toppings = False
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Success'),
                'message': _('Topping groups updated for %d products.', len(products)),
                'type': 'success',
                'sticky': False,
            }
        }
