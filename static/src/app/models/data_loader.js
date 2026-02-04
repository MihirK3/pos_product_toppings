/** @odoo-module */

import { PosStore } from "@point_of_sale/app/store/pos_store";
import { patch } from "@web/core/utils/patch";

patch(PosStore.prototype, {
    async _loadServerData() {
        const loaded = await super._loadServerData(...arguments);
        
        // Load topping groups
        await this.models['pos.topping.group'].load_data({
            domain: [['active', '=', true]],
            fields: ['name', 'sequence', 'min_selection', 'max_selection', 'is_global', 'active'],
        });
        
        // Load toppings
        await this.models['pos.topping'].load_data({
            domain: [['active', '=', true]],
            fields: ['name', 'sequence', 'group_id', 'product_id', 'is_default', 'active'],
        });
        
        return loaded;
    }
});
