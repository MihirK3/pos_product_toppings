/** @odoo-module */

import { AbstractAwaitablePopup } from "@point_of_sale/app/popup/abstract_awaitable_popup";
import { _t } from "@web/core/l10n/translation";
import { Component, useState } from "@odoo/owl";

export class ToppingSelectionPopup extends AbstractAwaitablePopup {
    static template = "pos_product_toppings.ToppingSelectionPopup";
    static defaultProps = {
        confirmText: _t("Confirm"),
        cancelText: _t("Cancel"),
        title: _t("Select Toppings"),
        body: "",
    };

    setup() {
        super.setup();
        
        this.state = useState({
            groups: this._initializeGroups(),
            validationErrors: {},
        });
    }

    _initializeGroups() {
        const groups = this.props.toppingGroups || [];
        return groups.map(group => ({
            id: group.id,
            name: group.name,
            min_selection: group.min_selection,
            max_selection: group.max_selection,
            toppings: group.toppings.map(topping => ({
                ...topping,
                selected: this.props.existingToppings?.some(t => t.id === topping.id) || topping.is_default,
            })),
        }));
    }

    toggleTopping(group, topping) {
        const maxSelection = group.max_selection;
        const selectedCount = group.toppings.filter(t => t.selected).length;
        
        if (!topping.selected && maxSelection > 0 && selectedCount >= maxSelection) {
            // Max selection reached
            return;
        }
        
        topping.selected = !topping.selected;
        this._validateGroup(group);
    }

    _validateGroup(group) {
        const selectedCount = group.toppings.filter(t => t.selected).length;
        const minSelection = group.min_selection;
        const maxSelection = group.max_selection;
        
        let error = null;
        
        if (minSelection > 0 && selectedCount < minSelection) {
            error = _t(`Please select at least ${minSelection} topping(s)`);
        } else if (maxSelection > 0 && selectedCount > maxSelection) {
            error = _t(`You can select maximum ${maxSelection} topping(s)`);
        }
        
        this.state.validationErrors[group.id] = error;
    }

    _validateAll() {
        let isValid = true;
        
        for (const group of this.state.groups) {
            this._validateGroup(group);
            if (this.state.validationErrors[group.id]) {
                isValid = false;
            }
        }
        
        return isValid;
    }

    getSelectedToppings() {
        const selected = [];
        
        for (const group of this.state.groups) {
            for (const topping of group.toppings) {
                if (topping.selected) {
                    selected.push({
                        id: topping.id,
                        name: topping.name,
                        product_id: topping.product_id,
                        price: topping.price,
                    });
                }
            }
        }
        
        return selected;
    }

    async confirm() {
        if (!this._validateAll()) {
            return;
        }
        
        const selectedToppings = this.getSelectedToppings();
        this.props.resolve({ confirmed: true, payload: selectedToppings });
        this.props.close();
    }

    cancel() {
        this.props.resolve({ confirmed: false, payload: null });
        this.props.close();
    }

    getTotalPrice() {
        let total = 0;
        for (const group of this.state.groups) {
            for (const topping of group.toppings) {
                if (topping.selected) {
                    total += topping.price;
                }
            }
        }
        return total;
    }
}
