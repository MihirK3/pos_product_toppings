# POS Product Toppings & Modifiers Module

## Overview
A comprehensive Odoo v18 Community module that enables restaurant-style topping and modifier functionality in the Point of Sale system. Perfect for pizzerias, cafes, burger joints, and any food service business requiring customizable products.

## Features

### Core Functionality
- **Multi-level Topping Groups**: Organize toppings into logical categories (Cheese, Vegetables, Sauces, etc.)
- **Child-Line Architecture**: Clean data model where toppings are stored as linked order lines
- **Per-Quantity Pricing**: Topping costs automatically multiply with base product quantity
- **Flexible Selection Rules**: Set minimum and maximum selections per group
- **Default Selections**: Pre-select commonly chosen toppings
- **Global Toppings**: Apply toppings to entire orders, not just individual products

### Management Tools
- **Mass Assignment Wizard**: Bulk assign, replace, or remove topping groups across multiple products
- **Visual Product Configuration**: Intuitive UI for managing product-topping relationships
- **Active/Inactive Control**: Enable/disable toppings and groups without deletion
- **Sequence Management**: Control display order of groups and toppings

### POS Experience
- **Interactive Popup**: Clean, modern topping selection interface
- **Real-time Validation**: Enforce min/max selection rules
- **Price Preview**: Show total topping cost before confirmation
- **Smart Quantity Sync**: Topping quantities auto-update with parent product
- **Visual Indicators**: Clear display of toppings in cart and receipts

### Printing & Receipts
- **Receipt Integration**: Toppings print indented under parent products
- **Kitchen Orders**: Full topping details for accurate order preparation
- **Backend Orders**: Complete order history with topping relationships

## Architecture

### Data Model

#### pos.topping.group
- Groups organize related toppings
- Support min/max selection rules
- Can be global (order-level) or product-specific
- Sortable by sequence

#### pos.topping
- Individual topping/modifier options
- Linked to product for pricing/inventory
- Belongs to one group
- Can be marked as default selection

#### product.template
- `has_toppings` flag enables topping functionality
- Many2many relation to topping groups
- Automatic variant synchronization

#### pos.order.line
- `is_topping` flag identifies topping lines
- `parent_line_id` links to base product
- `topping_id` references topping configuration
- Child lines automatically inherit quantity changes

### POS Frontend Architecture

#### Models
- **Product Extension**: Adds `getToppingGroups()` and `hasToppings()` methods
- **PosStore Extension**: Loads and indexes topping data, builds product mappings
- **Orderline Extension**: Manages parent-child relationships, quantity sync, serialization

#### Components
- **ToppingSelectionPopup**: Interactive multi-group topping selector with validation
- **ProductScreen Override**: Intercepts product clicks to show topping popup
- **OrderReceipt Override**: Formats toppings with indentation

#### Data Flow
1. Product clicked → Check `hasToppings()`
2. Fetch topping groups via `getToppingGroups()`
3. Show ToppingSelectionPopup
4. User selects toppings
5. Create base product line
6. Create child topping lines via `addTopping()`
7. Sync quantities on parent changes

## Installation

1. Copy the `pos_product_toppings` folder to your Odoo addons directory
2. Update the apps list: `Settings → Apps → Update Apps List`
3. Search for "POS Product Toppings"
4. Click "Install"

## Configuration

### Step 1: Create Topping Groups
1. Go to `Point of Sale → Toppings → Topping Groups`
2. Click "Create"
3. Set name (e.g., "Cheese Options")
4. Configure min/max selections (0 = no limit)
5. Choose if global (order-level) or product-specific

### Step 2: Add Toppings
1. In the topping group form, go to "Toppings" tab
2. Add lines with:
   - Name (display name)
   - Product (for pricing - must exist in Products)
   - Sequence (display order)
   - Default selection (optional)

### Step 3: Assign to Products
**Option A - Single Product:**
1. Open product form
2. Check "Has Toppings"
3. Go to "Toppings" tab
4. Add topping groups

**Option B - Mass Assignment:**
1. Go to product tree view
2. Select multiple products
3. `Action → Mass Assign Topping Groups`
4. Choose action (Add/Replace/Remove)
5. Select groups
6. Click "Apply"

### Step 4: Configure POS
1. Ensure products are available in POS
2. Products with toppings will automatically show popup on click

## Usage in POS

### Adding Products with Toppings
1. Click product in POS
2. Popup shows available topping groups
3. Select desired toppings (respecting min/max rules)
4. Price preview shown at bottom
5. Click "Confirm" to add to cart

### Modifying Quantities
- Change base product quantity
- Topping quantities update automatically
- All prices recalculate accordingly

### Viewing in Cart
- Base product shows normally
- Toppings appear indented below with "+" prefix
- Individual prices visible

### Receipt Output
```
Pizza Margherita                    $12.00
  + Extra Cheese                     $2.00
  + Olives                           $1.50
```

## Technical Details

### Backend Models

```python
# Topping Group
pos.topping.group
- name: char (required, translatable)
- sequence: integer
- min_selection: integer
- max_selection: integer
- is_global: boolean
- topping_ids: one2many (pos.topping)
- product_tmpl_ids: many2many (product.template)

# Topping
pos.topping
- name: char (required, translatable)
- sequence: integer
- group_id: many2one (pos.topping.group, required)
- product_id: many2one (product.product, required)
- is_default: boolean

# Order Line Extension
pos.order.line
- is_topping: boolean
- topping_id: many2one (pos.topping)
- parent_line_id: many2one (pos.order.line)
- child_line_ids: one2many (pos.order.line)
```

### JavaScript API

```javascript
// Check if product has toppings
if (product.hasToppings()) {
    const groups = product.getToppingGroups();
}

// Add topping to line
line.addTopping(topping, toppingProduct, quantity);

// Remove all toppings
line.removeToppings();

// Get topping lines
const toppingLines = line.getToppingLines();

// Check if line is topping
if (line.isTopping()) {
    const parent = line.getParentLine();
}
```

### Extending the Module

#### Add Custom Validation
```python
class PosTopping(models.Model):
    _inherit = 'pos.topping'
    
    @api.constrains('custom_field')
    def _check_custom_validation(self):
        # Add your validation logic
        pass
```

#### Customize Popup Appearance
```javascript
import { ToppingSelectionPopup } from "@pos_product_toppings/app/components/topping_selection_popup";
import { patch } from "@web/core/utils/patch";

patch(ToppingSelectionPopup.prototype, {
    // Your customizations
});
```

#### Add Fields to Receipt
Inherit `order_receipt.xml` template and add custom fields.

## Troubleshooting

### Toppings Not Showing in POS
1. Verify product has "Has Toppings" checked
2. Ensure topping groups are assigned
3. Check toppings are active
4. Verify topping products exist and are available in POS
5. Refresh POS session

### Validation Errors on Save
1. Ensure topping product is unique within group
2. Check all required fields are filled
3. Verify product is set to "Can be Sold"

### Quantities Not Syncing
1. Ensure parent-child relationship is set correctly
2. Check `parent_line_id` is properly assigned
3. Verify `set_quantity` override is loaded

## Best Practices

1. **Product Organization**: Use consistent naming (e.g., "TOPPING - Cheese")
2. **Pricing Strategy**: Set topping product prices for easy updates
3. **Group Design**: Keep groups focused (5-10 toppings max per group)
4. **Default Selections**: Use sparingly for truly common choices
5. **Testing**: Test min/max rules thoroughly before going live
6. **Training**: Train staff on quantity sync behavior

## Compatibility

- **Odoo Version**: 18.0 Community
- **Dependencies**: point_of_sale, product
- **Database**: PostgreSQL 12+
- **Browser**: Chrome 90+, Firefox 88+, Safari 14+

## Support & Development

### Reporting Issues
- Check existing documentation first
- Provide Odoo version and module version
- Include error logs if applicable
- Describe steps to reproduce

### Feature Requests
- Explain use case clearly
- Provide examples from other systems
- Consider if it fits module scope

### Contributing
- Follow Odoo coding guidelines
- Write clear commit messages
- Include tests for new features
- Update documentation

## Roadmap

### Planned Features
- [ ] Topping photos in popup
- [ ] Price tiers (S/M/L pricing)
- [ ] Conditional toppings (if X then Y)
- [ ] Topping inventory tracking
- [ ] Customer favorites save
- [ ] Nutrition information display

## License

LGPL-3

## Credits

- Developed for Odoo v18 Community
- Follows Odoo best practices and guidelines
- Uses standard OWL framework

## Version History

### 1.0.0 (Current)
- Initial release
- Core topping functionality
- Mass assignment wizard
- Receipt integration
- POS popup interface

---

For questions or support, contact your Odoo administrator or module developer.
