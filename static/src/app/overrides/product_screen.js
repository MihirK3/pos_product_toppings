/** @odoo-module */

import { ProductScreen } from "@point_of_sale/app/screens/product_screen/product_screen";
import { patch } from "@web/core/utils/patch";
import { ToppingSelectionPopup } from "@pos_product_toppings/app/components/topping_selection_popup";

patch(ProductScreen.prototype, {
    async _onClickProduct(clickedProduct) {
        // Check if product has toppings
        if (clickedProduct.hasToppings && clickedProduct.hasToppings()) {
            await this._addProductWithToppings(clickedProduct);
        } else {
            await super._onClickProduct(clickedProduct);
        }
    },

    async _addProductWithToppings(product) {
        const toppingGroups = product.getToppingGroups();
        
        if (!toppingGroups || toppingGroups.length === 0) {
            // No topping groups, add normally
            return super._onClickProduct(product);
        }
        
        // Show topping selection popup
        const { confirmed, payload } = await this.popup.add(ToppingSelectionPopup, {
            title: `Select Toppings for ${product.display_name}`,
            toppingGroups: toppingGroups,
        });
        
        if (!confirmed) {
            return;
        }
        
        // Add the base product
        const line = await super._onClickProduct(product);
        
        if (!line) {
            return;
        }
        
        // Add selected toppings as child lines
        if (payload && payload.length > 0) {
            for (const topping of payload) {
                const toppingProduct = this.pos.getToppingProduct(topping.product_id);
                if (toppingProduct) {
                    line.addTopping(topping, toppingProduct);
                }
            }
        }
        
        return line;
    },

    async _setValue(val) {
        // Handle quantity changes for lines with toppings
        const selectedLine = this.currentOrder.get_selected_orderline();
        if (selectedLine && !selectedLine.isTopping()) {
            // Will automatically update topping quantities via set_quantity override
        }
        return super._setValue(val);
    }
});
