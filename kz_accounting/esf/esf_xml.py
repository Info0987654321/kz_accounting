# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
# For license information, please see license.txt

import frappe
from frappe.utils import flt, formatdate

@frappe.whitelist()
def generate_esf_xml(invoice_name):
    inv = frappe.get_doc("Sales Invoice", invoice_name)
    comp = frappe.get_doc("Company", inv.company)
    cust = frappe.get_doc("Customer", inv.customer)

    seller_bin = comp.get("custom_bin") or comp.get("tax_id") or "000000000000"
    seller_iik = comp.get("custom_iik") or ""
    seller_bik = comp.get("custom_bik") or ""
    seller_bank = comp.get("custom_bank_name") or ""
    seller_kbe = comp.get("custom_kbe") or "17"

    buyer_bin = cust.get("custom_bin") or cust.get("tax_id") or ""
    buyer_name = frappe.utils.escape_html(cust.customer_name)
    inv_date = formatdate(inv.posting_date, "dd.MM.yyyy")

    items_xml = ""
    for idx, row in enumerate(inv.items, start=1):
        vat_rate = 0
        vat_amount = 0.0
        total_with_vat = flt(row.amount)
        if flt(inv.total_taxes_and_charges) > 0 and flt(inv.net_total) > 0:
            vat_rate = 12
            vat_amount = round(flt(row.amount) * 0.12, 2)
            total_with_vat = round(flt(row.amount) + vat_amount, 2)

        items_xml += f"""        <product>
            <rowNumber>{idx}</rowNumber>
            <description>{frappe.utils.escape_html(row.item_name)}</description>
            <unitCode>796</unitCode>
            <quantity>{flt(row.qty)}</quantity>
            <unitPrice>{flt(row.rate):.2f}</unitPrice>
            <priceWithoutTax>{flt(row.amount):.2f}</priceWithoutTax>
            <ndsRate>{vat_rate}</ndsRate>
            <ndsAmount>{vat_amount:.2f}</ndsAmount>
            <priceWithTax>{total_with_vat:.2f}</priceWithTax>
        </product>\n"""

    xml_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<invoiceContainer xmlns="namespace.esf">
    <invoiceSet>
        <invoice invoiceType="ORDINARY_INVOICE">
            <num>{inv.name}</num>
            <date>{inv_date}</date>
            <turnoverDate>{inv_date}</turnoverDate>
            <currencyCode>KZT</currencyCode>
            <sellers>
                <seller>
                    <tin>{seller_bin}</tin>
                    <name>{frappe.utils.escape_html(comp.company_name)}</name>
                    <kbe>{seller_kbe}</kbe>
                    <iik>{seller_iik}</iik>
                    <bik>{seller_bik}</bik>
                    <bank>{frappe.utils.escape_html(seller_bank)}</bank>
                </seller>
            </sellers>
            <customers>
                <customer>
                    <tin>{buyer_bin}</tin>
                    <name>{buyer_name}</name>
                </customer>
            </customers>
            <products>
{items_xml}            </products>
            <totalPriceWithoutTax>{flt(inv.net_total):.2f}</totalPriceWithoutTax>
            <totalNdsAmount>{flt(inv.total_taxes_and_charges):.2f}</totalNdsAmount>
            <totalPriceWithTax>{flt(inv.grand_total):.2f}</totalPriceWithTax>
        </invoice>
    </invoiceSet>
</invoiceContainer>"""

    return {
        "filename": f"ESF_{inv.name}_{seller_bin}.xml",
        "xml": xml_content
    }
