# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
# For license information, please see license.txt

import frappe

def setup_kz_payroll_components():
    companies = frappe.get_all("Company", {"country": "Kazakhstan"}, pluck="name")
    if not companies:
        return

    components = [
        # Начисления (Earnings)
        {"name": "Base Salary (Oklad)", "abbr": "BASE", "type": "Earning", "account_prefix": "7210"},
        {"name": "Doctor Service Bonus", "abbr": "DOC_BONUS", "type": "Earning", "account_prefix": "7010"},
        # Удержания сотрудника (Deductions)
        {"name": "OPV (Pension 10%)", "abbr": "OPV", "type": "Deduction", "account_prefix": "3220", "formula": "base * 0.10"},
        {"name": "VOSMS (Medical Ins 2%)", "abbr": "VOSMS", "type": "Deduction", "account_prefix": "3210", "formula": "base * 0.02"},
        {"name": "IPN (Income Tax 10%)", "abbr": "IPN", "type": "Deduction", "account_prefix": "3120", "formula": "(base - OPV - VOSMS) * 0.10"}
    ]

    for comp in components:
        if not frappe.db.exists("Salary Component", comp["name"]):
            doc = frappe.get_doc({
                "doctype": "Salary Component",
                "salary_component": comp["name"],
                "salary_component_abbr": comp["abbr"],
                "type": comp["type"],
                "amount_based_on_formula": 1 if comp.get("formula") else 0,
                "formula": comp.get("formula", "")
            })
            for company in companies:
                abbr = frappe.db.get_value("Company", company, "abbr")
                acc = frappe.db.get_value("Account", {"company": company, "name": ["like", f"{comp['account_prefix']}%"]})
                if acc:
                    doc.append("accounts", {"company": company, "account": acc})
            doc.insert(ignore_permissions=True)

    frappe.db.commit()
