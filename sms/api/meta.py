import frappe


@frappe.whitelist(allow_guest=True)
def get_programs():
    return frappe.get_all(
        "Program",
        fields=["name", "program_name", "program_code", "department"],
        order_by="program_name asc"
    )


@frappe.whitelist(allow_guest=True)
def get_academic_years():
    return frappe.get_all(
        "Academic Year",
        fields=["name", "year_name"],
        order_by="year_name desc"
    )


@frappe.whitelist(allow_guest=True)
def get_course_options():
    return frappe.get_all(
        "Course",
        fields=["name", "course_name", "course_code", "department", "academic_year", "batch"],
        order_by="course_name asc"
    )


@frappe.whitelist(allow_guest=True)
def get_departments():
    return frappe.get_all(
        "Department",
        fields=["name", "department_name", "department_code"],
        order_by="department_name asc"
    )


@frappe.whitelist(allow_guest=True)
def get_batches():
    rows = frappe.get_all(
        "Student",
        fields=["batch"],
        filters={"batch": ["!=", ""]},
        group_by="batch",
        order_by="batch desc"
    )
    return [{"name": row.batch, "batch": row.batch} for row in rows if row.batch]
