# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
# For license information, please see license.txt

import frappe

@frappe.whitelist()
def download_1c_sales_register(from_date, to_date, company=None):
    filters = {
        "docstatus": 1,
        "posting_date": ["between", [from_date, to_date]]
    }
    if company:
        filters["company"] = company

    invoices = frappe.get_all(
        "Sales Invoice",
        filters=filters,
        fields=["name", "posting_date", "customer", "customer_name", "net_total", "total_taxes_and_charges", "grand_total", "status"]
    )

    rows = [["Document No", "Date", "Customer Name", "BIN/IIN", "Net Amount (KZT)", "VAT (KZT)", "Total (KZT)", "Status"]]
    for inv in invoices:
        bin_iin = frappe.db.get_value("Customer", inv.customer, "tax_id") or ""
        rows.append([
            inv.name,
            str(inv.posting_date),
            inv.customer_name,
            bin_iin,
            inv.net_total,
            inv.total_taxes_and_charges,
            inv.grand_total,
            inv.status
        ])

    return rows
