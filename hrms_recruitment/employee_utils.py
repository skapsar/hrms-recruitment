import frappe
from frappe.utils import add_months, nowdate, getdate

def notify_probation_completion():
    today = getdate(nowdate())
    print("➡️ Today:", today)

    employees = frappe.get_all(
        "Employee",
        filters={"employee_status": "Probation"},
        fields=["name", "employee_name", "designation", "department", "date_of_joining"]
    )
    print("➡️ Employees found in Probation:", employees)

    for emp in employees:
        doj = getdate(emp.date_of_joining)
        probation_end = add_months(doj, 1)
        print(f"➡️ Employee {emp.employee_name} DOJ={doj}, Probation End={probation_end}")

        if probation_end == today:
            subject = f"Probation Completed: {emp.employee_name}"
            message = f"""
            Dear HR Manager,<br><br>
            Employee <b>{emp.employee_name}</b> has completed the 3-month probation period.<br><br>
            <b>Details:</b><br>
            - Employee ID: {emp.name}<br>
            - Designation: {emp.designation}<br>
            - Department: {emp.department}<br>
            - Date of Joining: {emp.date_of_joining}<br><br>
            Please review and update the employee status.<br><br>
            Regards,<br>
            ERP System
            """

            print(f"➡️ Sending email for {emp.employee_name} to skaapsar8149@gmail.com")

            frappe.sendmail(
                recipients=["skaapsar8149@gmail.com"],
                subject=subject,
                message=message
            )
        else:
            print(f"❌ Employee {emp.employee_name} not yet completing probation")
