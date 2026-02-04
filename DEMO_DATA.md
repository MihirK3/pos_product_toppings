# Demo Data for POS Product Toppings

This directory would contain demo XML files for testing.

Example structure:
```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Demo Products -->
    <record id="product_topping_cheese" model="product.product">
        <field name="name">Extra Cheese</field>
        <field name="default_code">TOPPING-CHEESE</field>
        <field name="list_price">2.00</field>
        <field name="type">consu</field>
        <field name="available_in_pos">True</field>
    </record>
    
    <!-- Demo Topping Groups -->
    <record id="topping_group_pizza" model="pos.topping.group">
        <field name="name">Pizza Toppings</field>
        <field name="sequence">10</field>
        <field name="min_selection">0</field>
        <field name="max_selection">0</field>
    </record>
    
    <!-- Demo Toppings -->
    <record id="topping_extra_cheese" model="pos.topping">
        <field name="name">Extra Cheese</field>
        <field name="group_id" ref="topping_group_pizza"/>
        <field name="product_id" ref="product_topping_cheese"/>
        <field name="is_default">False</field>
    </record>
</odoo>
```

To enable demo data:
1. Add 'demo' folder to module structure
2. Add demo XML files
3. Reference in __manifest__.py under 'demo': []
4. Install module with demo data enabled
