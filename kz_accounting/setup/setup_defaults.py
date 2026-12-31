# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
# For license information, please see license.txt

import frappe

def setup_kz_defaults():
    companies = frappe.get_all("Company", {"country": "Kazakhstan"}, pluck="name")
    for company in companies:
        abbr = frappe.db.get_value("Company", company, "abbr")
        cash_account = f"1010 - Cash on Hand - {abbr}"
        bank_account = f"1030 - Cash in Bank (Current Accounts) - {abbr}"
        vat_account = f"3130 - Value Added Tax (VAT Payable) - {abbr}"

        if not frappe.db.exists("Account", cash_account):
            continue

        # 1. Настройка способов оплаты РК (Наличные, Kaspi QR, Безналичный расчет)
        payment_modes = [
            {"name": "Cash (KZT)", "type": "Cash", "account": cash_account},
            {"name": "Kaspi QR / POS", "type": "Bank", "account": bank_account},
            {"name": "Bank Transfer (Wire)", "type": "Bank", "account": bank_account}
        ]

        for pm in payment_modes:
            if not frappe.db.exists("Mode of Payment", pm["name"]):
                doc = frappe.get_doc({
                    "doctype": "Mode of Payment",
                    "mode_of_payment": pm["name"],
                    "type": pm["type"],
                    "enabled": 1
                })
                doc.insert(ignore_permissions=True)

            doc = frappe.get_doc("Mode of Payment", pm["name"])
            if not any(row.company == company for row in doc.accounts):
                doc.append("accounts", {
                    "company": company,
                    "default_account": pm["account"]
                })
                doc.save(ignore_permissions=True)

        # 2. Шаблон налога: Без НДС (Освобождено от НДС по ст. 394 НК РК — для медуслуг)
        exempt_title = f"VAT Exempt (Medical Services KZ) - {abbr}"
        if not frappe.db.exists("Sales Taxes and Charges Template", exempt_title):
            frappe.get_doc({
                "doctype": "Sales Taxes and Charges Template",
                "title": "VAT Exempt (Medical Services KZ)",
                "company": company,
                "is_default": 1,
                "taxes": []
            }).insert(ignore_permissions=True)

        # 3. Шаблон налога: С НДС (для немедицинских товаров и плательщиков НДС)
        if frappe.db.exists("Account", vat_account):
            vat_title = f"Kazakhstan VAT 12% - {abbr}"
            if not frappe.db.exists("Sales Taxes and Charges Template", vat_title):
                frappe.get_doc({
                    "doctype": "Sales Taxes and Charges Template",
                    "title": "Kazakhstan VAT 12%",
                    "company": company,
                    "is_default": 0,
                    "taxes": [{
                        "charge_type": "On Net Total",
                        "account_head": vat_account,
                        "description": "VAT (NDS) Kazakhstan",
                        "rate": 12
                    }]
                }).insert(ignore_permissions=True)

    frappe.db.commit()

def setup_kz_workspace():
    mod = frappe.db.get_value("Module Def", {"app_name": "kz_accounting"}, "name")
    if not frappe.db.exists("Workspace", "KZ Accounting"):
        frappe.get_doc({
            "doctype": "Workspace",
            "name": "KZ Accounting",
            "label": "KZ Accounting",
            "title": "KZ Accounting",
            "module": mod,
            "icon": "accounting",
            "public": 1,
            "is_hidden": 0,
            "content": '[{"id":"hdr1","type":"header","data":{"text":"<span class=\\"h4\\"><b>KZ Accounting & Taxes</b></span>","col":12}},{"id":"sc1","type":"shortcut","data":{"shortcut_name":"KZ Tax Declaration","col":4}},{"id":"sc2","type":"shortcut","data":{"shortcut_name":"Sales Invoice","col":4}},{"id":"sc3","type":"shortcut","data":{"shortcut_name":"Chart of Accounts","col":4}}]',
            "shortcuts": [
                {"label": "KZ Tax Declaration", "type": "DocType", "link_to": "KZ Tax Declaration"},
                {"label": "Sales Invoice", "type": "DocType", "link_to": "Sales Invoice"},
                {"label": "Chart of Accounts", "type": "DocType", "link_to": "Account"}
            ]
        }).insert(ignore_permissions=True)
        frappe.db.commit()
