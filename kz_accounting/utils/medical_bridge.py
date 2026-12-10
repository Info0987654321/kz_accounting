import frappe

def on_sales_invoice_submit(doc, method=None):
    # Проверяем, установлен ли медицинский модуль на сайте
    if "healthcare" not in frappe.get_installed_apps():
        return

    # Проверяем, указан ли врач в счете
    practitioner = doc.get("ref_practitioner")
    if not practitioner:
        return

    # Ищем привязанного сотрудника (Employee) к карточке врача (Healthcare Practitioner)
    employee = frappe.db.get_value("Healthcare Practitioner", practitioner, "employee")
    if not employee:
        return

    # Берем процент бонуса врача (по умолчанию 30%, если не задано кастомное поле)
    commission_percent = frappe.db.get_value("Healthcare Practitioner", practitioner, "custom_commission_percent") or 30.0
    bonus_amount = float(doc.net_total) * (float(commission_percent) / 100.0)

    if bonus_amount <= 0:
        return

    # Создаем разовое начисление (Additional Salary) в HRMS для этого врача
    if frappe.db.exists("Salary Component", "Doctor Service Bonus"):
        add_sal = frappe.get_doc({
            "doctype": "Additional Salary",
            "employee": employee,
            "salary_component": "Doctor Service Bonus",
            "amount": round(bonus_amount, 2),
            "payroll_date": doc.posting_date,
            "company": doc.company,
            "overwrite_salary_structure_amount": 0
        })
        add_sal.insert(ignore_permissions=True)
        add_sal.submit()
