# Quick Start Guide - POS Product Toppings

## 🚀 5-Minute Setup

### Prerequisites
- Odoo v18 Community installed
- Point of Sale module active
- At least one POS configuration

### Installation (2 minutes)

**Option 1: Automatic**
```bash
unzip pos_product_toppings.zip
cd pos_product_toppings
chmod +x install.sh
./install.sh
```

**Option 2: Manual**
1. Extract ZIP to your Odoo addons folder
2. Restart Odoo: `sudo systemctl restart odoo`
3. Update Apps List: Settings → Apps → Update Apps List
4. Search "POS Product Toppings" and Install

### First Configuration (3 minutes)

**1. Create Products (if needed)**
```
Name: Extra Cheese
SKU: TOPPING-CHEESE
Price: $2.00
Type: Consumable
Available in POS: ✓
```

**2. Create Topping Group**
- Go to: Point of Sale → Toppings → Topping Groups
- Click Create
- Name: "Pizza Toppings"
- Min Selection: 0
- Max Selection: 0 (unlimited)

**3. Add Toppings**
In the group form, Toppings tab:
- Add: Extra Cheese → Product: Extra Cheese
- Add: Pepperoni → Product: Pepperoni
- Save

**4. Configure Product**
- Open your main product (e.g., Pizza)
- Check "Has Toppings"
- Toppings tab → Add "Pizza Toppings" group
- Save

**5. Test in POS**
- Open POS
- Click the product
- Select toppings in popup
- Done! ✓

## 📋 Common Scenarios

### Scenario: Coffee Shop
```
Group: Milk (Min: 1, Max: 1)
  - Whole Milk (Default)
  - Skim Milk
  - Oat Milk (+$0.75)

Group: Extras (Min: 0, Max: 3)
  - Whipped Cream ($0.50)
  - Vanilla Shot ($0.50)
  - Extra Espresso ($1.00)
```

### Scenario: Burger Restaurant
```
Group: Standard Toppings (Min: 0, Max: unlimited)
  - Lettuce (Free)
  - Tomato (Free)
  - Onion (Free)

Group: Premium Add-ons (Min: 0, Max: 5)
  - Cheese ($1.00)
  - Bacon ($2.00)
  - Avocado ($1.50)
```

## 🎯 Key Features

### ✅ What It Does
- Shows popup when clicking products with toppings
- Validates min/max selection rules
- Auto-syncs topping quantities with product
- Prints toppings indented on receipts
- Tracks everything in backend

### ✅ What Makes It Great
- Clean child-line architecture
- Per-quantity pricing
- Mass assignment tools
- No complex configuration
- Works out of the box

## 📖 Documentation

- **README.md**: Full technical documentation
- **IMPLEMENTATION_GUIDE.md**: Detailed setup examples
- **TESTING_GUIDE.md**: Complete test procedures
- **CHANGELOG.md**: Version history

## 🆘 Quick Troubleshooting

**Popup not showing?**
→ Check "Has Toppings" is enabled on product
→ Verify topping group is assigned
→ Refresh POS session

**Quantities not syncing?**
→ Clear browser cache
→ Restart POS session

**Toppings not on receipt?**
→ Update module
→ Clear cache and test

## 💡 Pro Tips

1. **Use consistent naming**: "TOPPING - Name" for products
2. **Start small**: Configure 1-2 products first
3. **Test thoroughly**: Try edge cases before going live
4. **Train staff**: Show them how quantity sync works
5. **Use mass assignment**: For bulk operations

## 📞 Support

- Check documentation first
- Review troubleshooting guide
- Contact your Odoo partner
- Submit issues with full details

## ✨ What's Next?

After basic setup:
1. Add more topping groups
2. Configure advanced rules (min/max)
3. Use mass assignment for bulk products
4. Customize receipt formatting
5. Set up kitchen printers

---

**You're ready! Start taking orders with toppings! 🎉**
