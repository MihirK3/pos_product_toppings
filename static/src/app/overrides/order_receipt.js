/** @odoo-module */

import { OrderReceipt } from "@point_of_sale/app/screens/receipt_screen/receipt/order_receipt";
import { patch } from "@web/core/utils/patch";

patch(OrderReceipt.prototype, {
    isTopping(line) {
        return line.is_topping === true;
    },

    getIndentedProductName(line) {
        if (this.isTopping(line)) {
            return `  + ${line.get_product().display_name}`;
        }
        return line.get_full_product_name();
    }
});
