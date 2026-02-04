/** @odoo-module */

import { Product } from "@point_of_sale/app/store/models";
import { patch } from "@web/core/utils/patch";

patch(Product.prototype, {
    /**
     * Get topping groups for this product
     * @returns {Array} Array of topping group data
     */
    getToppingGroups() {
        if (!this.has_toppings) {
            return [];
        }
        
        const groups = this.pos.toppingGroupsByProduct[this.id] || [];
        return groups.filter(g => !g.is_global);
    },
    
    /**
     * Check if product has toppings configured
     * @returns {boolean}
     */
    hasToppings() {
        return this.has_toppings && this.getToppingGroups().length > 0;
    }
});
