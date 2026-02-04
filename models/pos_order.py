# -*- coding: utf-8 -*-
from odoo import models, fields, api


class PosOrder(models.Model):
    _inherit = 'pos.order'

    def _export_for_ui(self, order):
        """Add topping information to order export"""
        result = super()._export_for_ui(order)
        
        # Add topping line relationships
        for line_data in result.get('lines', []):
            line = self.env['pos.order.line'].browse(line_data[2].get('id'))
            if line:
                line_data[2]['parent_line_id'] = line.parent_line_id.id if line.parent_line_id else False
                line_data[2]['is_topping'] = line.is_topping
                line_data[2]['topping_id'] = line.topping_id.id if line.topping_id else False
        
        return result
    
    def _prepare_order_line(self, order_line):
        """Extend order line preparation to include topping data"""
        vals = super()._prepare_order_line(order_line)
        
        # Add topping-specific fields
        vals.update({
            'is_topping': order_line.get('is_topping', False),
            'topping_id': order_line.get('topping_id', False),
            'parent_line_id': order_line.get('parent_line_id', False),
        })
        
        return vals
