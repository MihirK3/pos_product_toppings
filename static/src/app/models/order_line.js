/** @odoo-module */

import { Orderline } from "@point_of_sale/app/store/models";
import { patch } from "@web/core/utils/patch";

patch(Orderline.prototype, {
    setup(_defaultObj, options) {
        super.setup(...arguments);
        this.is_topping = this.is_topping || false;
        this.topping_id = this.topping_id || false;
        this.parent_line_id = this.parent_line_id || false;
        this.child_lines = this.child_lines || [];
    },

    /**
     * Check if this line is a topping
     */
    isTopping() {
        return this.is_topping === true;
    },

    /**
     * Get parent line if this is a topping
     */
    getParentLine() {
        if (!this.parent_line_id) {
            return null;
        }
        return this.order.lines.find(line => line.uuid === this.parent_line_id);
    },

    /**
     * Get child topping lines
     */
    getToppingLines() {
        return this.order.lines.filter(line => line.parent_line_id === this.uuid);
    },

    /**
     * Add a topping to this line
     */
    addTopping(topping, toppingProduct, quantity = null) {
        const toppingQty = quantity !== null ? quantity : this.quantity;
        
        const toppingLine = this.order.add_product(toppingProduct, {
            quantity: toppingQty,
            price: topping.price,
            merge: false,
        });
        
        if (toppingLine) {
            toppingLine.is_topping = true;
            toppingLine.topping_id = topping.id;
            toppingLine.parent_line_id = this.uuid;
            this.child_lines.push(toppingLine.uuid);
        }
        
        return toppingLine;
    },

    /**
     * Remove all toppings from this line
     */
    removeToppings() {
        const toppingLines = this.getToppingLines();
        for (const line of toppingLines) {
            this.order.removeOrderline(line);
        }
        this.child_lines = [];
    },

    /**
     * Update topping quantities when parent quantity changes
     */
    set_quantity(quantity, keep_price) {
        super.set_quantity(quantity, keep_price);
        
        // Update child topping quantities
        if (!this.is_topping) {
            const toppingLines = this.getToppingLines();
            for (const toppingLine of toppingLines) {
                toppingLine.set_quantity(quantity, true);
            }
        }
    },

    /**
     * Get display name including topping indicator
     */
    get_full_product_name() {
        if (this.is_topping) {
            return `  + ${super.get_full_product_name()}`;
        }
        return super.get_full_product_name();
    },

    /**
     * Serialize for backend
     */
    export_as_JSON() {
        const json = super.export_as_JSON();
        json.is_topping = this.is_topping;
        json.topping_id = this.topping_id;
        json.parent_line_id = this.parent_line_id;
        return json;
    },

    /**
     * Initialize from JSON
     */
    init_from_JSON(json) {
        super.init_from_JSON(json);
        this.is_topping = json.is_topping || false;
        this.topping_id = json.topping_id || false;
        this.parent_line_id = json.parent_line_id || false;
    },

    /**
     * Check if line can be merged with another
     */
    can_be_merged_with(orderline) {
        // Topping lines should never be merged
        if (this.is_topping || orderline.is_topping) {
            return false;
        }
        return super.can_be_merged_with(orderline);
    }
});
