# Copyright (c) 2025, shaik_apsar and contributors
# For license information, please see license.txt

import frappe

def execute(filters=None):
    columns = [
        {"label": "Employee", "fieldname": "employee", "fieldtype": "Link", "options": "Employee", "width": 200},
        {"label": "Tax Regime", "fieldname": "tax_regime", "fieldtype": "Data", "width": 120},
        {"label": "Gross Pay", "fieldname": "gross", "fieldtype": "Currency", "width": 120},
        {"label": "Deductions", "fieldname": "deductions", "fieldtype": "Currency", "width": 120},
        {"label": "Net Pay", "fieldname": "net", "fieldtype": "Currency", "width": 120},
    ]

    data = []
    slips = frappe.get_all("Salary Slip", fields=["employee", "salary_structure", "gross_pay", "total_deduction", "net_pay"])
    for s in slips:
        tax_regime = "Old Regime" if "Old" in s.salary_structure else "New Regime"
        data.append({
            "employee": s.employee,
            "tax_regime": tax_regime,
            "gross": s.gross_pay,
            "deductions": s.total_deduction,
            "net": s.net_pay
        })

    return columns, data
