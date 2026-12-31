// SPDX-License-Identifier: GPL-3.0-or-later
// Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
// For license information, please see license.txt

frappe.ui.form.on('KZ Tax Declaration', {
    refresh: function(frm) {
        frm.add_custom_button(__('Calculate (Fill Form)'), function() {
            if (!frm.doc.company || !frm.doc.form_type || !frm.doc.year || !frm.doc.period) {
                frappe.msgprint(__('Please select Company, Form Type, Tax Year and Period first.'));
                return;
            }
            frappe.call({
                method: 'kz_accounting.fno.fno_engine.calculate_declaration',
                args: {
                    company: frm.doc.company,
                    form_type: frm.doc.form_type,
                    year: frm.doc.year,
                    period: frm.doc.period
                },
                callback: function(r) {
                    if (r.message) {
                        frm.clear_table('lines');
                        r.message.forEach(function(row) {
                            let child = frm.add_child('lines');
                            child.line_code = row.line_code;
                            child.description = row.description;
                            child.amount = row.amount;
                        });
                        frm.refresh_field('lines');
                        frappe.show_alert({message: __('Declaration calculated!'), indicator: 'green'});
                    }
                }
            });
        }).addClass('btn-primary');

        if (!frm.is_new()) {
            frm.add_custom_button(__('Download XML (KNP)'), function() {
                frappe.call({
                    method: 'kz_accounting.fno.fno_engine.generate_fno_xml',
                    args: { docname: frm.doc.name },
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
            });
        }
    }
});
