#!/bin/bash

# POS Product Toppings Installation Script
# For Odoo v18 Community Edition

set -e

echo "=========================================="
echo "POS Product Toppings Module Installer"
echo "=========================================="
echo ""

# Check if running as root
if [ "$EUID" -eq 0 ]; then 
    echo "⚠️  Warning: Running as root. Consider running as odoo user."
fi

# Get Odoo addons path
read -p "Enter your Odoo addons path (default: /opt/odoo/addons): " ADDONS_PATH
ADDONS_PATH=${ADDONS_PATH:-/opt/odoo/addons}

# Validate path exists
if [ ! -d "$ADDONS_PATH" ]; then
    echo "❌ Error: Directory $ADDONS_PATH does not exist"
    exit 1
fi

echo ""
echo "Installing to: $ADDONS_PATH"
echo ""

# Get current directory
MODULE_PATH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Copy module
echo "📦 Copying module files..."
cp -r "$MODULE_PATH" "$ADDONS_PATH/pos_product_toppings"

# Set permissions
echo "🔒 Setting permissions..."
chown -R odoo:odoo "$ADDONS_PATH/pos_product_toppings" 2>/dev/null || echo "⚠️  Could not set ownership (may need sudo)"
chmod -R 755 "$ADDONS_PATH/pos_product_toppings"

echo ""
echo "✅ Module files copied successfully!"
echo ""
echo "Next steps:"
echo "1. Restart Odoo service:"
echo "   sudo systemctl restart odoo"
echo ""
echo "2. Update apps list in Odoo:"
echo "   Settings → Apps → Update Apps List"
echo ""
echo "3. Install the module:"
echo "   Search for 'POS Product Toppings' and click Install"
echo ""
echo "4. Configure:"
echo "   Point of Sale → Toppings → Create your first topping group"
echo ""
echo "📚 Documentation available in:"
echo "   - README.md: Architecture and overview"
echo "   - IMPLEMENTATION_GUIDE.md: Step-by-step setup"
echo "   - CHANGELOG.md: Version history"
echo ""
echo "Happy selling! 🍕"
