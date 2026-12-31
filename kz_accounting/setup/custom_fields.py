# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
# For license information, please see license.txt

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def setup_kz_custom_fields():
    custom_fields = {
        "Company": [
            {
                "fieldname": "custom_kz_section",
                "label": "Реквизиты Республики Казахстан",
                "fieldtype": "Section Break",
                "insert_after": "tax_id"
            },
            {
                "fieldname": "custom_bin",
                "label": "БИН организации",
                "fieldtype": "Data",
                "length": 12,
                "insert_after": "custom_kz_section"
            },
            {
                "fieldname": "custom_kbe",
                "label": "КБе (Код бенефициара)",
                "fieldtype": "Data",
                "default": "17",
                "length": 2,
                "insert_after": "custom_bin"
            },
            {
                "fieldname": "custom_tax_regime",
                "label": "Налоговый режим РК",
                "fieldtype": "Select",
                "options": "ОУР (без НДС)\nОУР (с НДС)\nУпрощенная декларация",
                "default": "ОУР (без НДС)",
                "insert_after": "custom_kbe"
            },
            {
                "fieldname": "custom_iik",
                "label": "ИИК (IBAN)",
                "fieldtype": "Data",
                "length": 20,
                "insert_after": "custom_tax_regime"
            },
            {
                "fieldname": "custom_bik",
                "label": "БИК банка",
                "fieldtype": "Data",
                "length": 8,
                "insert_after": "custom_iik"
            },
            {
                "fieldname": "custom_bank_name",
                "label": "Наименование банка",
                "fieldtype": "Data",
                "insert_after": "custom_bik"
            }
            
        ],
        "Customer": [
            {
                "fieldname": "custom_iin_bin",
                "label": "ИИН / БИН",
                "fieldtype": "Data",
                "length": 12,
                "insert_after": "tax_id"
            },
            {
                "fieldname": "custom_kbe",
                "label": "КБе",
                "fieldtype": "Data",
                "default": "17",
                "length": 2,
                "insert_after": "custom_iin_bin"
            },
            {
                "fieldname": "custom_is_non_resident",
                "label": "Нерезидент РК",
                "fieldtype": "Check",
                "insert_after": "custom_kbe"
            },
            {
                "fieldname": "custom_iik",
                "label": "ИИК (IBAN)",
                "fieldtype": "Data",
                "length": 20,
                "insert_after": "custom_is_non_resident"
            },
            {
                "fieldname": "custom_bik",
                "label": "БИК банка",
                "fieldtype": "Data",
                "length": 8,
                "insert_after": "custom_iik"
            },
            {
                "fieldname": "custom_bank_name",
                "label": "Наименование банка",
                "fieldtype": "Data",
                "insert_after": "custom_bik"
            }

        ],
        "Supplier": [
            {
                "fieldname": "custom_iin_bin",
                "label": "ИИН / БИН",
                "fieldtype": "Data",
                "length": 12,
                "insert_after": "tax_id"
            },
            {
                "fieldname": "custom_kbe",
                "label": "КБе",
                "fieldtype": "Data",
                "default": "17",
                "length": 2,
                "insert_after": "custom_iin_bin"
            },
            {
                "fieldname": "custom_iik",
                "label": "ИИК (IBAN)",
                "fieldtype": "Data",
                "length": 20,
                "insert_after": "custom_kbe"
            },
            {
                "fieldname": "custom_bik",
                "label": "БИК банка",
                "fieldtype": "Data",
                "length": 8,
                "insert_after": "custom_iik"
            },
            {
                "fieldname": "custom_bank_name",
                "label": "Наименование банка",
                "fieldtype": "Data",
                "insert_after": "custom_bik"
            }

        ],
        "Item": [
            {
                "fieldname": "custom_tnved_code",
                "label": "Код ТН ВЭД ЕАЭС / ГСВС",
                "fieldtype": "Data",
                "length": 10,
                "insert_after": "item_group"
            },
            {
                "fieldname": "custom_origin_sign",
                "label": "Признак происхождения (ЭСФ)",
                "fieldtype": "Select",
                "options": "6\n5\n4\n3\n2\n1",
                "default": "6",
                "insert_after": "custom_tnved_code"
            }
        ],
        "Account": [
            {
                "fieldname": "custom_kz_account_code",
                "label": "Код счета ТСБУ РК",
                "fieldtype": "Data",
                "insert_after": "account_number"
            },
            {
                "fieldname": "custom_fno_100_line",
                "label": "Строка ФНО 100.00 / 910.00",
                "fieldtype": "Data",
                "insert_after": "custom_kz_account_code"
            },
            {
                "fieldname": "custom_fno_300_line",
                "label": "Строка ФНО 300.00 (НДС)",
                "fieldtype": "Data",
                "insert_after": "custom_fno_100_line"
            }
        ],
        "Warehouse": [
            {
                "fieldname": "custom_vs_warehouse_id",
                "label": "ID Виртуального склада (ИС ЭСФ)",
                "fieldtype": "Data",
                "insert_after": "warehouse_type"
            }
        ],
        "Sales Invoice": [
            {
                "fieldname": "custom_esf_section",
                "label": "ЭСФ и Фискализация РК",
                "fieldtype": "Section Break",
                "insert_after": "remarks"
            },
            {
                "fieldname": "custom_esf_status",
                "label": "Статус ЭСФ",
                "fieldtype": "Select",
                "options": "Не выписан\nВ очереди\nВыписан\nОшибка",
                "default": "Не выписан",
                "read_only": 1,
                "insert_after": "custom_esf_section"
            },
            {
                "fieldname": "custom_esf_reg_number",
                "label": "Регистрационный номер ЭСФ",
                "fieldtype": "Data",
                "read_only": 1,
                "insert_after": "custom_esf_status"
            },
            {
                "fieldname": "custom_kkm_fiscal_number",
                "label": "Фискальный признак ККМ",
                "fieldtype": "Data",
                "read_only": 1,
                "insert_after": "custom_esf_reg_number"
            },
            {
                "fieldname": "custom_kkm_receipt_url",
                "label": "Ссылка на чек ОФД",
                "fieldtype": "Data",
                "read_only": 1,
                "insert_after": "custom_kkm_fiscal_number"
            }
        ]
    }
    if "healthcare" in frappe.get_installed_apps():
        custom_fields["Healthcare Practitioner"] = [
                {
                    "fieldname": "custom_commission_percent",
                    "label": "Doctor Commission (%)",
                    "fieldtype": "Percent",
                    "default": "30",
                    "insert_after": "employee"
                }
            ]

    create_custom_fields(custom_fields, update=True)
