# POS Toppings Implementation Guide

## Quick Start (15 Minutes)

### 1. Install Module (2 min)
```bash
# Copy to addons directory
cp -r pos_product_toppings /path/to/odoo/addons/

# Restart Odoo
sudo systemctl restart odoo

# Install via UI
Settings → Apps → Update Apps List → Search "POS Product Toppings" → Install
```

### 2. Create Sample Data (5 min)

#### Products (if not exist)
```
Product: Cheese (SKU: CHEESE-001, Price: $2.00)
Product: Pepperoni (SKU: PEPPERONI-001, Price: $2.50)
Product: Mushrooms (SKU: MUSHROOM-001, Price: $1.50)
Product: Pizza Margherita (SKU: PIZZA-MARG, Price: $12.00)
```

#### Topping Group: "Pizza Toppings"
- Min Selection: 0
- Max Selection: 0 (unlimited)
- Toppings:
  1. Extra Cheese → Product: Cheese
  2. Pepperoni → Product: Pepperoni
  3. Mushrooms → Product: Mushrooms

### 3. Configure Product (3 min)
1. Open "Pizza Margherita"
2. Check "Has Toppings"
3. Toppings tab → Add "Pizza Toppings" group
4. Ensure "Available in POS" is checked
5. Save

### 4. Test in POS (5 min)
1. Open POS session
2. Click "Pizza Margherita"
3. Select toppings in popup
4. Verify cart shows indented toppings
5. Process order and check receipt

## Real-World Scenarios

### Scenario 1: Pizza Restaurant

**Requirements:**
- Multiple topping categories
- Unlimited selections
- Default cheese on all pizzas

**Setup:**
```
Group: Cheese (Min: 0, Max: 0)
  - Mozzarella (Default: Yes)
  - Cheddar
  - Parmesan

Group: Meats (Min: 0, Max: 5)
  - Pepperoni
  - Italian Sausage
  - Ham
  - Bacon

Group: Vegetables (Min: 0, Max: 5)
  - Bell Peppers
  - Onions
  - Mushrooms
  - Olives
  - Tomatoes
```

### Scenario 2: Coffee Shop

**Requirements:**
- Milk type (must choose one)
- Optional flavor shots
- Size-based pricing handled separately

**Setup:**
```
Group: Milk Type (Min: 1, Max: 1)
  - Whole Milk (Default: Yes)
  - 2% Milk
  - Skim Milk
  - Oat Milk (+$0.75)
  - Almond Milk (+$0.75)

Group: Flavor Shots (Min: 0, Max: 3)
  - Vanilla ($0.50)
  - Caramel ($0.50)
  - Hazelnut ($0.50)
  - Mocha ($0.75)
```

### Scenario 3: Burger Joint

**Requirements:**
- Must choose bun type
- Free standard toppings
- Premium toppings cost extra

**Setup:**
```
Group: Bun Type (Min: 1, Max: 1)
  - Regular Bun (Default: Yes, Price: $0)
  - Whole Wheat ($0.50)
  - Gluten-Free ($1.50)

Group: Standard Toppings (Min: 0, Max: 0)
  - Lettuce (Free)
  - Tomato (Free)
  - Onion (Free)
  - Pickles (Free)

Group: Premium Toppings (Min: 0, Max: 5)
  - Cheese ($1.00)
  - Bacon ($2.00)
  - Avocado ($1.50)
  - Fried Egg ($1.00)
```

## Advanced Configuration

### Multi-Location Setup
```python
# In each location, ensure topping products are available
# Set stock levels appropriately
# Configure POS to show only available products
```

### Price Management Strategy

**Option 1: Simple Pricing**
- Each topping product has one price
- Same price regardless of base product

**Option 2: Pricelist-Based**
- Use Odoo pricelists for complex pricing
- Different prices for dine-in vs. delivery
- Member discounts apply automatically

**Option 3: Size-Based**
- Create separate topping products per size
- Group: "Small Toppings", "Large Toppings"
- Assign appropriate groups to products

### Inventory Management

```python
# Track topping inventory
1. Enable inventory on topping products
2. Set reorder rules
3. POS will prevent selling when out of stock
4. Use product substitution if needed
```

### Kitchen Display Integration

```xml
<!-- Customize kitchen receipt template -->
<t t-name="custom.KitchenReceipt">
    <t t-foreach="getOrderlines()" t-as="line">
        <div class="orderline">
            <t t-if="!line.is_topping">
                <strong><t t-esc="line.quantity"/> x <t t-esc="line.product_name"/></strong>
            </t>
            <t t-if="line.is_topping">
                <span class="topping">+ <t t-esc="line.product_name"/></span>
            </t>
        </div>
    </t>
</t>
```

## Mass Operations

### Bulk Assignment Example

**Scenario:** Add "Sauce Options" to all burgers

```
1. Go to Products
2. Filter by category = "Burgers"
3. Select all burger products
4. Action → Mass Assign Topping Groups
5. Action: Add Groups
6. Select: "Sauce Options"
7. Enable Toppings: Yes
8. Click Apply
```

### Seasonal Updates

**Example:** Add "Holiday Toppings" group

```python
# Create new group
holiday_group = env['pos.topping.group'].create({
    'name': 'Holiday Specials',
    'sequence': 100,
})

# Add toppings
env['pos.topping'].create([
    {
        'name': 'Cranberry Sauce',
        'group_id': holiday_group.id,
        'product_id': cranberry_product.id,
    },
    {
        'name': 'Pumpkin Spice',
        'group_id': holiday_group.id,
        'product_id': pumpkin_product.id,
    }
])

# Bulk assign to products
products.write({
    'topping_group_ids': [(4, holiday_group.id)]
})
```

### Remove Discontinued Items

```
1. Find discontinued topping products
2. Set topping to inactive (don't delete)
3. Historical orders remain intact
4. POS won't show inactive toppings
```

## Performance Optimization

### For Large Menus (100+ products)

```python
# Index frequently queried fields
CREATE INDEX idx_pos_topping_group_id ON pos_topping(group_id);
CREATE INDEX idx_pos_order_line_parent ON pos_order_line(parent_line_id);
```

### Frontend Caching

```javascript
// Topping data loads on POS start
// Cached in browser for session
// Minimal server round-trips
```

### Database Optimization

```sql
-- Regular maintenance
VACUUM ANALYZE pos_topping;
VACUUM ANALYZE pos_topping_group;
VACUUM ANALYZE pos_order_line;
```

## Training Materials

### Staff Training Checklist

- [ ] How to add product with toppings
- [ ] Understanding min/max selections
- [ ] Changing quantities (syncs toppings)
- [ ] Removing topping lines
- [ ] Reading receipts with toppings
- [ ] Handling special requests (notes)
- [ ] Voiding lines with toppings

### Quick Reference Card

```
ADD PRODUCT WITH TOPPINGS:
1. Click product
2. Select toppings in popup
3. Click Confirm

CHANGE QUANTITY:
1. Select base product line
2. Enter new quantity
3. Toppings auto-update

REMOVE TOPPING:
1. Select topping line
2. Click X or set qty to 0

NOTES:
- Base product in bold
- Toppings indented with "+"
- Prices shown individually
```

## Troubleshooting Guide

### Issue: Popup Not Appearing

**Diagnosis:**
```javascript
// In browser console
pos.db.product_by_id[PRODUCT_ID].has_toppings
// Should return true
```

**Solutions:**
1. Check "Has Toppings" enabled
2. Verify topping groups assigned
3. Refresh POS session
4. Clear browser cache

### Issue: Wrong Topping Quantities

**Diagnosis:**
```python
# Check parent-child relationships
line = env['pos.order.line'].browse(LINE_ID)
print(line.parent_line_id)
print(line.child_line_ids)
```

**Solutions:**
1. Ensure parent_line_id is set
2. Check set_quantity override loaded
3. Verify no custom quantity logic conflicts

### Issue: Toppings Not on Receipt

**Diagnosis:**
- Check receipt template inheritance
- Verify `is_topping` field saved
- Test with default receipt first

**Solutions:**
1. Update module (may need template fix)
2. Clear browser cache
3. Check receipt printer settings

### Issue: Validation Errors

**Common Causes:**
- Duplicate product in same group
- Required fields missing
- Product not saleable
- Database constraint violations

**Debug Steps:**
```python
# Check for duplicates
duplicate = env['pos.topping'].search([
    ('group_id', '=', GROUP_ID),
    ('product_id', '=', PRODUCT_ID),
])
print(len(duplicate))  # Should be 1 or 0
```

## Migration from Other Systems

### From Custom Module

```python
# Export existing data
old_toppings = env['old.topping'].search([])
for old_topping in old_toppings:
    # Create in new structure
    new_topping = env['pos.topping'].create({
        'name': old_topping.name,
        'group_id': mapped_group_id,
        'product_id': old_topping.product_id.id,
    })
```

### From Spreadsheet

```python
import pandas as pd

df = pd.read_excel('toppings.xlsx')
for _, row in df.iterrows():
    group = env['pos.topping.group'].search([
        ('name', '=', row['Group'])
    ], limit=1)
    
    if not group:
        group = env['pos.topping.group'].create({
            'name': row['Group']
        })
    
    product = env['product.product'].search([
        ('default_code', '=', row['SKU'])
    ], limit=1)
    
    env['pos.topping'].create({
        'name': row['Topping Name'],
        'group_id': group.id,
        'product_id': product.id,
        'is_default': row['Default'] == 'Yes',
    })
```

## API Integration

### Create Order with Toppings via API

```python
# RPC call example
params = {
    'lines': [
        [0, 0, {
            'product_id': PIZZA_ID,
            'qty': 1,
            'price_unit': 12.00,
        }],
        [0, 0, {
            'product_id': CHEESE_PRODUCT_ID,
            'qty': 1,
            'price_unit': 2.00,
            'is_topping': True,
            'topping_id': CHEESE_TOPPING_ID,
            'parent_line_id': 0,  # Reference to line index
        }],
    ]
}
```

## Backup and Recovery

### Backup Topping Configuration

```bash
# Export topping data
odoo-bin shell -d DATABASE << EOF
import pickle
groups = env['pos.topping.group'].search([])
toppings = env['pos.topping'].search([])
data = {
    'groups': groups.read(),
    'toppings': toppings.read(),
}
with open('topping_backup.pkl', 'wb') as f:
    pickle.dump(data, f)
EOF
```

### Restore Configuration

```python
import pickle
with open('topping_backup.pkl', 'rb') as f:
    data = pickle.load(f)

for group_data in data['groups']:
    # Recreate groups
    # Handle ID mapping
    pass
```

---

**Next Steps:**
1. Review specific scenario matching your business
2. Prepare sample data
3. Test in demo environment
4. Train staff
5. Go live!

**Need Help?** Contact your Odoo partner or system administrator.
