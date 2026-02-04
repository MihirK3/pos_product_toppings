/** @odoo-module */

import { Orderline } from "@point_of_sale/app/generic_components/orderline/orderline";
import { patch } from "@web/core/utils/patch";

patch(Orderline.prototype, {
    get addedClasses() {
        const classes = super.addedClasses || "";
        if (this.props.line.isTopping && this.props.line.isTopping()) {
            return `${classes} topping-line`;
        }
        return classes;
    }
});
