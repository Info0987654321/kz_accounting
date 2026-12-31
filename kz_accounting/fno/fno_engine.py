# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
# For license information, please see license.txt

import calendar
import frappe
from frappe.utils import flt

def get_period_dates(year, period):
    year = int(year)
    mapping = {
        "Q1 (Jan-Mar)": (1, 3),
        "Q2 (Apr-Jun)": (4, 6),
        "Q3 (Jul-Sep)": (7, 9),
        "Q4 (Oct-Dec)": (10, 12),
        "H1 (Jan-Jun)": (1, 6),
        "H2 (Jul-Dec)": (7, 12),
        "Full Year": (1, 12),
    }
    start_m, end_m = mapping.get(period, (1, 12))
    last_day = calendar.monthrange(year, end_m)[1]
    return f"{year}-{start_m:02d}-01", f"{year}-{end_m:02d}-{last_day:02d}"

@frappe.whitelist()
def calculate_declaration(company, form_type, year, period):
    from_date, to_date = get_period_dates(year, period)
    lines = []

    if form_type == "200.00":
        # Сбор данных из проведенных расчетных листков (Salary Slip) за период
        slips = frappe.get_all(
            "Salary Slip",
            filters={"company": company, "docstatus": 1, "start_date": [">=", from_date], "end_date": ["<=", to_date]},
            fields=["name", "gross_pay"]
        )
        slip_names = [s.name for s in slips]
        gross_total = sum(flt(s.gross_pay) for s in slips)

        def get_comp_sum(abbr):
            if not slip_names:
                return 0.0
            res = frappe.db.sql(
                "SELECT SUM(amount) FROM `tabSalary Detail` WHERE parent IN %s AND abbr=%s",
                (slip_names, abbr)
            )
            return flt(res[0][0]) if res and res[0][0] else 0.0

        opv = get_comp_sum("OPV")
        vosms = get_comp_sum("VOSMS")
        ipn = get_comp_sum("IPN")

        lines = [
            {"line_code": "200.00.001", "description": "Total Accrued Employee Income (Gross Pay)", "amount": round(gross_total, 2)},
            {"line_code": "200.00.002", "description": "Individual Income Tax (IPN 10%) Payable", "amount": round(ipn, 2)},
            {"line_code": "200.00.005", "description": "Mandatory Pension Contributions (OPV 10%)", "amount": round(opv, 2)},
            {"line_code": "200.00.008", "description": "Mandatory Medical Insurance (VOSMS 2%)", "amount": round(vosms, 2)},
        ]

    elif form_type == "910.00":
        # Упрощенная декларация: доход из Sales Invoice (счет 6010 / Sales Invoice)
        inv = frappe.db.sql(
            "SELECT SUM(net_total) FROM `tabSales Invoice` WHERE company=%s AND docstatus=1 AND posting_date BETWEEN %s AND %s",
            (company, from_date, to_date)
        )
        revenue = flt(inv[0][0]) if inv and inv[0][0] else 0.0
        tax_3pct = round(revenue * 0.03, 2)
        lines = [
            {"line_code": "910.00.001", "description": "Total Revenue for Half-Year (Simplified Regime)", "amount": round(revenue, 2)},
            {"line_code": "910.00.005", "description": "Calculated Tax Amount (3% of Revenue)", "amount": tax_3pct},
            {"line_code": "910.00.008", "description": "IPN / KPN Payable (50% of Calculated Tax)", "amount": round(tax_3pct * 0.5, 2)},
            {"line_code": "910.00.009", "description": "Social Tax Payable (50% of Calculated Tax)", "amount": round(tax_3pct * 0.5, 2)},
        ]

    elif form_type in ("100.00", "220.00"):
        # Годовые декларации КПН (100.00) / ИПН (220.00): Доходы (6000) минус Расходы (7000)
        inc = frappe.db.sql(
            """SELECT SUM(credit - debit) FROM `tabGL Entry`
               WHERE company=%s AND is_cancelled=0 AND posting_date BETWEEN %s AND %s AND account LIKE '6%%'""",
            (company, from_date, to_date)
        )
        exp = frappe.db.sql(
            """SELECT SUM(debit - credit) FROM `tabGL Entry`
               WHERE company=%s AND is_cancelled=0 AND posting_date BETWEEN %s AND %s AND account LIKE '7%%'""",
            (company, from_date, to_date)
        )
        total_inc = flt(inc[0][0]) if inc and inc[0][0] else 0.0
        total_exp = flt(exp[0][0]) if exp and exp[0][0] else 0.0
        taxable = max(0.0, total_inc - total_exp)
        rate = 0.20 if form_type == "100.00" else 0.10
        prefix = "100" if form_type == "100.00" else "220"

        lines = [
            {"line_code": f"{prefix}.00.001", "description": "Aggregate Annual Income (Revenue)", "amount": round(total_inc, 2)},
            {"line_code": f"{prefix}.00.009", "description": "Total Deductions (Operating & Medical Expenses)", "amount": round(total_exp, 2)},
            {"line_code": f"{prefix}.00.025", "description": "Taxable Income", "amount": round(taxable, 2)},
            {"line_code": f"{prefix}.00.030", "description": f"Calculated Tax ({int(rate*100)}%)", "amount": round(taxable * rate, 2)},
        ]

    return lines

@frappe.whitelist()
def generate_fno_xml(docname):
    doc = frappe.get_doc("KZ Tax Declaration", docname)
    comp = frappe.get_doc("Company", doc.company)
    bin_val = comp.get("custom_bin") or comp.get("tax_id") or "000000000000"

    rows_xml = ""
    for row in doc.lines:
        rows_xml += f'        <row code="{row.line_code}" description="{frappe.utils.escape_html(row.description)}">{flt(row.amount):.2f}</row>\n'

    xml_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<declaration form="{doc.form_type}" version="1.0" country="KZ">
    <header>
        <bin>{bin_val}</bin>
        <taxpayerName>{frappe.utils.escape_html(comp.company_name)}</taxpayerName>
        <taxYear>{doc.year}</taxYear>
        <period>{doc.period}</period>
        <currency>KZT</currency>
    </header>
    <sheet name="MainForm">
{rows_xml}    </sheet>
</declaration>"""

    return {
        "filename": f"FNO_{doc.form_type}_{bin_val}_{doc.year}.xml",
        "xml": xml_content
    }

