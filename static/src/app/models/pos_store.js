/** @odoo-module */

import { PosStore } from "@point_of_sale/app/store/pos_store";
import { patch } from "@web/core/utils/patch";

patch(PosStore.prototype, {
    async setup() {
        await super.setup(...arguments);
        this.toppingGroups = {};
        this.toppings = {};
        this.toppingGroupsByProduct = {};
    },

    async _processData(loadedData) {
        await super._processData(...arguments);
        
        // Load topping groups
        if (loadedData['pos.topping.group']) {
            for (const group of loadedData['pos.topping.group']) {
                this.toppingGroups[group.id] = group;
            }
        }
        
        // Load toppings
        if (loadedData['pos.topping']) {
            for (const topping of loadedData['pos.topping']) {
                this.toppings[topping.id] = topping;
            }
        }
        
        // Build topping groups by product mapping
        this._buildToppingGroupsByProduct();
    },

    _buildToppingGroupsByProduct() {
        // Clear existing mapping
        this.toppingGroupsByProduct = {};
        
        // Build mapping for each product
        for (const product of this.models['product.product'].getAll()) {
            if (product.has_toppings) {
                const groups = product.get_topping_groups();
                if (groups && groups.length > 0) {
                    this.toppingGroupsByProduct[product.id] = this._processToppingGroups(groups);
                }
            }
        }
        
        // Load global topping groups
        this.globalToppingGroups = Object.values(this.toppingGroups)
            .filter(g => g.is_global && g.active)
            .map(g => this._processSingleGroup(g))
            .sort((a, b) => a.sequence - b.sequence);
    },

    _processToppingGroups(groups) {
        return groups.map(g => this._processSingleGroup(g))
            .filter(g => g.toppings.length > 0)
            .sort((a, b) => a.sequence - b.sequence);
    },

    _processSingleGroup(groupData) {
        const toppings = groupData.toppings || [];
        return {
            id: groupData.id,
            name: groupData.name,
            sequence: groupData.sequence || 0,
            min_selection: groupData.min_selection || 0,
            max_selection: groupData.max_selection || 0,
            is_global: groupData.is_global || false,
            toppings: toppings.map(t => ({
                id: t.id,
                name: t.name,
                product_id: t.product_id,
                price: t.price || 0,
                is_default: t.is_default || false,
                sequence: t.sequence || 0,
            })).sort((a, b) => a.sequence - b.sequence)
        };
    },

    getToppingProduct(productId) {
        return this.models['product.product'].get(productId);
    },

    getTopping(toppingId) {
        return this.toppings[toppingId];
    },

    getToppingGroup(groupId) {
        return this.toppingGroups[groupId];
    }
});
