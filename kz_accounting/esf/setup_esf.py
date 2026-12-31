# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
# For license information, please see license.txt

import frappe

def setup_kz_esf_client_script():
    js_code = """
frappe.ui.form.on('Sales Invoice', {
    refresh: function(frm) {
        if (frm.doc.docstatus === 1) {
            frm.add_custom_button(__('Download ESF (XML)'), function() {
                frappe.call({
                    method: 'kz_accounting.esf.esf_xml.generate_esf_xml',
                    args: { invoice_name: frm.doc.name },
                    callback: function(r) {
                        if (r.message) {
                            let blob = new Blob([r.message.xml], { type: 'application/xml;charset=utf-8;' });
                            let link = document.createElement('a');
                            link.href = URL.createObjectURL(blob);
                            link.download = r.message.filename;
                            link.click();
                        }
                    }
                });
            }, __('KZ Accounting'));
        }
    }
});
"""
    if not frappe.db.exists("Client Script", "KZ Sales Invoice - ESF"):
        frappe.get_doc({
            "doctype": "Client Script",
            "name": "KZ Sales Invoice - ESF",
            "dt": "Sales Invoice",
            "view": "Form",
            "enabled": 1,
            "script": js_code
        }).insert(ignore_permissions=True)
    else:
        frappe.db.set_value("Client Script", "KZ Sales Invoice - ESF", "script", js_code)
    frappe.db.commit()
