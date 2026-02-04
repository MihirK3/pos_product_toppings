# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class PosOrderLine(models.Model):
    _inherit = 'pos.order.line'

    is_topping = fields.Boolean(
        string='Is Topping',
        default=False,
        help="True if this line represents a topping/modifier"
    )
    
    topping_id = fields.Many2one(
        comodel_name='pos.topping',
        string='Topping',
        ondelete='restrict',
        help="The topping this line represents (if is_topping=True)"
    )
    
    parent_line_id = fields.Many2one(
        comodel_name='pos.order.line',
        string='Parent Line',
        ondelete='cascade',
        help="The base product line this topping is attached to"
    )
    
    child_line_ids = fields.One2many(
        comodel_name='pos.order.line',
        inverse_name='parent_line_id',
        string='Topping Lines',
        help="Topping lines attached to this base product"
    )
    
    topping_display_name = fields.Char(
        string='Topping Display',
        compute='_compute_topping_display_name',
        store=False
    )
    
    @api.depends('is_topping', 'topping_id', 'full_product_name')
    def _compute_topping_display_name(self):
        for line in self:
            if line.is_topping and line.topping_id:
                line.topping_display_name = f"  + {line.topping_id.name}"
            else:
                line.topping_display_name = line.full_product_name
    
    def _export_for_ui(self, orderline):
        """Add topping data to line export"""
        result = super()._export_for_ui(orderline)
        result.update({
            'is_topping': orderline.is_topping,
            'topping_id': orderline.topping_id.id if orderline.topping_id else False,
            'parent_line_id': orderline.parent_line_id.id if orderline.parent_line_id else False,
        })
        return result
    
    @api.model
    def _order_line_fields(self, line, session_id=None):
        """Include topping fields in line creation"""
        fields = super()._order_line_fields(line, session_id)
        
        fields[2].update({
            'is_topping': line[2].get('is_topping', False),
            'topping_id': line[2].get('topping_id', False),
            'parent_line_id': line[2].get('parent_line_id', False),
        })
        
        return fields
