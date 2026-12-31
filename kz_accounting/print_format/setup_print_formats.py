# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
# For license information, please see license.txt

import os
import frappe

def setup_kz_print_formats():
    base_dir = frappe.get_app_path("kz_accounting", "print_format")
    formats = [
        {"name": "KZ Payment Invoice", "doc_type": "Sales Invoice", "file": "kz_invoice.html"},
        {"name": "KZ Act of Completion (Form R-1)", "doc_type": "Sales Invoice", "file": "kz_act_r1.html"}
    ]
    for fmt in formats:
        file_path = os.path.join(base_dir, fmt["file"])
        if not os.path.exists(file_path):
            continue
        with open(file_path, "r", encoding="utf-8") as f:
            html_content = f.read()
        if not frappe.db.exists("Print Format", fmt["name"]):
            frappe.get_doc({
                "doctype": "Print Format",
                "name": fmt["name"],
                "doc_type": fmt["doc_type"],
                "standard": "No",
                "custom_format": 1,
                "print_format_type": "Jinja",
                "html": html_content
            }).insert(ignore_permissions=True)
        else:
            frappe.db.set_value("Print Format", fmt["name"], "html", html_content)
    frappe.db.commit()
