// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
// For license information, please see license.txt

frappe.listview_settings['Sales Invoice'] = frappe.listview_settings['Sales Invoice'] || {};
const orig_onload = frappe.listview_settings['Sales Invoice'].onload;

frappe.listview_settings['Sales Invoice'].onload = function(listview) {
    if (orig_onload) {
        orig_onload(listview);
    }
    listview.page.add_inner_button(__('Export Registry for 1C (CSV)'), function() {
        let today = frappe.datetime.get_today();
        let first_day = frappe.datetime.month_start();
        frappe.call({
            method: 'kz_accounting.esf.export_1c.download_1c_sales_register',
            args: { from_date: first_day, to_date: today },
            callback: function(r) {
                if (r.message) {
                    frappe.tools.downloadify(r.message, null, '1C_Sales_Registry_KZ');
                }
            }
        });
    });
};
