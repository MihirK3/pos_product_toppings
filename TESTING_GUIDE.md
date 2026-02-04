# Testing Guide for POS Product Toppings

## Pre-Installation Testing

### Environment Check
- [ ] Odoo v18 Community installed
- [ ] PostgreSQL 12+ running
- [ ] Point of Sale module installed
- [ ] At least one POS configuration active
- [ ] Test products available

## Installation Testing

### Module Installation
1. Copy module to addons directory
2. Restart Odoo
3. Update apps list
4. Search for "POS Product Toppings"
5. Verify module appears
6. Click Install
7. Check for installation errors
8. Verify models created:
   ```sql
   SELECT * FROM ir_model WHERE model LIKE 'pos.topping%';
   ```

### Expected Result
- No errors during installation
- 2 new models created (pos.topping.group, pos.topping)
- Menu items appear under Point of Sale
- Views load without errors

## Backend Testing

### Test 1: Create Topping Group
**Steps:**
1. Go to POS → Toppings → Topping Groups
2. Click Create
3. Enter name: "Test Cheese Options"
4. Set min_selection: 1
5. Set max_selection: 3
6. Save

**Expected:**
- ✅ Group saved successfully
- ✅ Appears in list view
- ✅ Can be reopened and edited

### Test 2: Create Topping
**Prerequisites:** Create product "Extra Cheese" with price $2.00

**Steps:**
1. Open topping group
2. Go to Toppings tab
3. Add line:
   - Name: Extra Cheese
   - Product: Extra Cheese
   - Sequence: 10
   - Default: No
4. Save

**Expected:**
- ✅ Topping saved
- ✅ Price shows $2.00
- ✅ Product image displayed (if set)

### Test 3: Assign to Product
**Prerequisites:** Product "Pizza Margherita" exists

**Steps:**
1. Open Pizza Margherita product
2. Check "Has Toppings"
3. Go to Toppings tab
4. Add "Test Cheese Options" group
5. Save

**Expected:**
- ✅ Group assigned
- ✅ Can view group from product
- ✅ Topping count shows 1

### Test 4: Mass Assignment
**Steps:**
1. Go to Products
2. Select 3 different products
3. Action → Mass Assign Topping Groups
4. Action: Add Groups
5. Select "Test Cheese Options"
6. Enable Toppings: Yes
7. Apply

**Expected:**
- ✅ Success notification
- ✅ All 3 products have group assigned
- ✅ All have "Has Toppings" checked

### Test 5: Validation Rules
**Test duplicate prevention:**
1. Try to add same product twice in one group
2. Should fail with error message

**Test product requirement:**
1. Try to save topping without product
2. Should fail validation

## POS Testing

### Test 6: POS Session Startup
**Steps:**
1. Open POS session
2. Wait for loading to complete
3. Check browser console for errors

**Expected:**
- ✅ POS loads without errors
- ✅ Products with toppings appear normally
- ✅ No JavaScript errors in console

### Test 7: Add Product with Toppings
**Steps:**
1. In POS, click "Pizza Margherita"
2. Topping popup should appear
3. Verify popup shows:
   - Group name
   - Min/max selection rules
   - All toppings
   - Prices
   - Total preview
4. Select "Extra Cheese"
5. Click Confirm

**Expected:**
- ✅ Popup appears
- ✅ Base product added to cart
- ✅ Topping added as child line
- ✅ Topping indented with "+" prefix
- ✅ Prices correct
- ✅ Total updated

### Test 8: Quantity Synchronization
**Steps:**
1. Add Pizza with 1 topping
2. Select pizza line in cart
3. Change quantity to 3
4. Check topping line quantity

**Expected:**
- ✅ Topping quantity updates to 3
- ✅ Prices multiply correctly
- ✅ Total recalculates

### Test 9: Min/Max Selection Rules
**Setup:** Group with min=1, max=2

**Test min rule:**
1. Open popup
2. Try to confirm without selections
3. Should show error

**Test max rule:**
1. Select 2 toppings
2. Try to select 3rd
3. Should not allow

**Expected:**
- ✅ Validation messages appear
- ✅ Cannot confirm invalid selection
- ✅ Cannot exceed maximum

### Test 10: Default Selections
**Setup:** Mark one topping as default

**Steps:**
1. Open popup
2. Check if default topping pre-selected

**Expected:**
- ✅ Default topping checked
- ✅ Can be unchecked
- ✅ Included in price preview

### Test 11: Remove Topping Line
**Steps:**
1. Add product with toppings
2. Select topping line
3. Click X or set quantity to 0

**Expected:**
- ✅ Topping removed
- ✅ Base product remains
- ✅ Total updated

### Test 12: Multiple Products with Toppings
**Steps:**
1. Add Pizza with toppings
2. Add Burger with different toppings
3. Verify both sets of toppings correct

**Expected:**
- ✅ Each product has own toppings
- ✅ No mixing between products
- ✅ All quantities independent

## Receipt Testing

### Test 13: Print Receipt
**Steps:**
1. Complete order with toppings
2. Print receipt
3. Check formatting

**Expected:**
```
Pizza Margherita                    $12.00
  + Extra Cheese                     $2.00
  + Pepperoni                        $2.50
```
- ✅ Toppings indented
- ✅ All items visible
- ✅ Prices correct

### Test 14: Kitchen Order
**Steps:**
1. Configure kitchen printer
2. Send order with toppings
3. Check kitchen receipt

**Expected:**
- ✅ All items printed
- ✅ Toppings clearly associated
- ✅ Quantities correct

## Backend Order Testing

### Test 15: Order History
**Steps:**
1. Complete POS order with toppings
2. Go to POS → Orders
3. Open the order

**Expected:**
- ✅ Order lines show parent-child
- ✅ Topping display name correct
- ✅ Is_topping flag set
- ✅ Parent_line_id linked

### Test 16: Order Reporting
**Steps:**
1. Create several orders with toppings
2. Go to reporting
3. Check sales data

**Expected:**
- ✅ Base products counted
- ✅ Toppings counted separately
- ✅ Revenue attributed correctly

## Edge Cases

### Test 17: Cancel During Popup
**Steps:**
1. Open topping popup
2. Select toppings
3. Click Cancel

**Expected:**
- ✅ Product not added
- ✅ Cart unchanged
- ✅ No orphan lines

### Test 18: Quick Quantity Change
**Steps:**
1. Add product with toppings
2. Rapidly change quantity 5 times
3. Check final state

**Expected:**
- ✅ All toppings synced
- ✅ No duplicate lines
- ✅ Prices correct

### Test 19: Delete Base Product
**Steps:**
1. Add product with toppings
2. Delete base product line

**Expected:**
- ✅ Toppings also removed
- ✅ No orphan topping lines
- ✅ Cart total correct

### Test 20: Offline Mode
**Steps:**
1. Go offline (disconnect network)
2. Add products with toppings
3. Process order
4. Reconnect and sync

**Expected:**
- ✅ Orders queue properly
- ✅ Toppings preserved
- ✅ Sync completes
- ✅ All data intact

## Performance Testing

### Test 21: Large Menu
**Setup:** 50+ products, 20+ topping groups

**Steps:**
1. Load POS
2. Measure load time
3. Add various products
4. Check responsiveness

**Expected:**
- ✅ Load time < 5 seconds
- ✅ No lag in UI
- ✅ Popup opens quickly

### Test 22: Many Toppings
**Setup:** Product with 5 groups, 10 toppings each

**Steps:**
1. Open popup
2. Select multiple toppings
3. Confirm

**Expected:**
- ✅ Popup renders smoothly
- ✅ Selection responsive
- ✅ Cart updates quickly

### Test 23: Long Session
**Steps:**
1. Run POS for 8 hours
2. Process 100+ orders with toppings
3. Monitor memory usage

**Expected:**
- ✅ No memory leaks
- ✅ Performance stable
- ✅ No crashes

## Browser Compatibility

### Test 24: Multiple Browsers
**Test on:**
- [ ] Chrome 90+
- [ ] Firefox 88+
- [ ] Safari 14+
- [ ] Edge 90+

**Expected:**
- ✅ All features work
- ✅ Popup renders correctly
- ✅ No browser-specific errors

## Security Testing

### Test 25: Permissions
**Test as POS User:**
- [ ] Can view toppings
- [ ] Cannot edit groups
- [ ] Cannot delete toppings

**Test as POS Manager:**
- [ ] Full access to toppings
- [ ] Can mass assign
- [ ] Can modify all settings

**Expected:**
- ✅ Permissions enforced
- ✅ No unauthorized access

## Regression Testing

### After Updates
- [ ] Re-run all above tests
- [ ] Check for new bugs
- [ ] Verify existing functionality
- [ ] Test upgrade path

## Bug Reporting Template

When reporting bugs, include:

```
**Bug Title:** [Short description]

**Steps to Reproduce:**
1. 
2. 
3. 

**Expected Behavior:**
[What should happen]

**Actual Behavior:**
[What actually happens]

**Environment:**
- Odoo Version: 
- Module Version: 
- Browser: 
- OS: 

**Screenshots/Logs:**
[Attach if applicable]

**Console Errors:**
[JavaScript errors from browser console]
```

## Test Coverage Goals

- [ ] 100% of user-facing features tested
- [ ] All validation rules verified
- [ ] Edge cases covered
- [ ] Performance acceptable
- [ ] No critical bugs

## Sign-Off Checklist

Before production deployment:
- [ ] All tests passed
- [ ] No critical bugs
- [ ] Performance acceptable
- [ ] Staff trained
- [ ] Documentation reviewed
- [ ] Backup created
- [ ] Rollback plan ready

---

**Testing completed by:** ________________
**Date:** ________________
**Ready for production:** Yes / No
