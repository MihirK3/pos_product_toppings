# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class PosTopping(models.Model):
    _name = 'pos.topping'
    _description = 'POS Topping'
    _order = 'group_id, sequence, name'

    name = fields.Char(
        string='Topping Name',
        required=True,
        translate=True,
        help="Name of the topping"
    )
    
    sequence = fields.Integer(
        string='Sequence',
        default=10,
        help="Order in which toppings appear within their group"
    )
    
    group_id = fields.Many2one(
        comodel_name='pos.topping.group',
        string='Topping Group',
        required=True,
        ondelete='cascade',
        help="The group this topping belongs to"
    )
    
    product_id = fields.Many2one(
        comodel_name='product.product',
        string='Product',
        required=True,
        ondelete='restrict',
        domain=[('sale_ok', '=', True)],
        help="Product representing this topping (for pricing and inventory)"
    )
    
    price = fields.Float(
        string='Price',
        related='product_id.lst_price',
        readonly=True,
        help="Price per topping per base product quantity"
    )
    
    is_default = fields.Boolean(
        string='Default Selection',
        default=False,
        help="If checked, this topping is pre-selected in POS"
    )
    
    active = fields.Boolean(
        string='Active',
        default=True
    )
    
    image_128 = fields.Image(
        string='Image',
        related='product_id.image_128',
        readonly=True
    )
    
    @api.constrains('product_id', 'group_id')
    def _check_product_unique_in_group(self):
        """Ensure same product is not used twice in the same group"""
        for topping in self:
            duplicate = self.search([
                ('id', '!=', topping.id),
                ('group_id', '=', topping.group_id.id),
                ('product_id', '=', topping.product_id.id),
            ], limit=1)
            if duplicate:
                raise ValidationError(
                    _('The product "%s" is already used as a topping in group "%s".',
                      topping.product_id.name, topping.group_id.name)
                )
    
    def name_get(self):
        """Display topping with group name"""
        result = []
        for topping in self:
            name = f"[{topping.group_id.name}] {topping.name}"
            result.append((topping.id, name))
        return result
