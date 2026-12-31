# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
# For license information, please see license.txt

import frappe

def setup_kz_tax_declaration():
    # 1. Дочерняя таблица для строк декларации (KZ Tax Declaration Line)
    if not frappe.db.exists("DocType", "KZ Tax Declaration Line"):
        frappe.get_doc({
            "doctype": "DocType",
            "name": "KZ Tax Declaration Line",
            "module": "KzAccaunt",
            "custom": 1,
            "istable": 1,
            "fields": [
                {"fieldname": "line_code", "label": "Line Code", "fieldtype": "Data", "in_list_view": 1, "reqd": 1, "columns": 2},
                {"fieldname": "description", "label": "Description", "fieldtype": "Data", "in_list_view": 1, "reqd": 1, "columns": 5},
                {"fieldname": "amount", "label": "Amount (KZT)", "fieldtype": "Currency", "in_list_view": 1, "default": "0", "columns": 3}
            ]
        }).insert(ignore_permissions=True)

    # 2. Основной документ декларации (KZ Tax Declaration)
    if not frappe.db.exists("DocType", "KZ Tax Declaration"):
        frappe.get_doc({
            "doctype": "DocType",
            "name": "KZ Tax Declaration",
            "module": "KzAccaunt",
            "custom": 1,
            "autoname": "format:FNO-{form_type}-{year}-{period}-{####}",
            "fields": [
                {"fieldname": "company", "label": "Company", "fieldtype": "Link", "options": "Company", "reqd": 1, "in_list_view": 1},
                {"fieldname": "form_type", "label": "Form Type", "fieldtype": "Select", "options": "200.00\n910.00\n100.00\n220.00", "default": "200.00", "reqd": 1, "in_list_view": 1},
                {"fieldname": "col_1", "fieldtype": "Column Break"},
                {"fieldname": "year", "label": "Tax Year", "fieldtype": "Int", "default": "2026", "reqd": 1, "in_list_view": 1},
                {"fieldname": "period", "label": "Period", "fieldtype": "Select", "options": "Q1 (Jan-Mar)\nQ2 (Apr-Jun)\nQ3 (Jul-Sep)\nQ4 (Oct-Dec)\nH1 (Jan-Jun)\nH2 (Jul-Dec)\nFull Year", "default": "Q4 (Oct-Dec)", "reqd": 1, "in_list_view": 1},
                {"fieldname": "sec_lines", "label": "Declaration Lines", "fieldtype": "Section Break"},
                {"fieldname": "lines", "label": "Lines", "fieldtype": "Table", "options": "KZ Tax Declaration Line"}
            ],
            "permissions": [
                {"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1},
                {"role": "Accounts Manager", "read": 1, "write": 1, "create": 1, "delete": 1},
                {"role": "Accounts User", "read": 1, "write": 1, "create": 1}
            ]
        }).insert(ignore_permissions=True)

    frappe.db.commit()

def setup_kz_fno_client_script():
    with open(frappe.get_app_path("kz_accounting", "public", "js", "kz_tax_declaration.js"), "r", encoding="utf-8") as f:
        js_code = f.read()

    if not frappe.db.exists("Client Script", "KZ Tax Declaration - Form"):
        frappe.get_doc({
            "doctype": "Client Script",
            "name": "KZ Tax Declaration - Form",
            "dt": "KZ Tax Declaration",
            "view": "Form",
            "enabled": 1,
            "script": js_code
        }).insert(ignore_permissions=True)
    else:
        frappe.db.set_value("Client Script", "KZ Tax Declaration - Form", "script", js_code)
    frappe.db.commit()
