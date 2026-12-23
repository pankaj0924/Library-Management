import frappe
from frappe.model.document import Document


class LibraryMembership(Document):
    def before_submit(self):
        exists = frappe.db.exists(
            "Library Membership",
            {
                "library_member": self.library_member,
                "docstatus": 1,
                "from_date": ["<=", self.to_date],
                "to_date": [">=", self.from_date],
            },
        )

        if exists:
            frappe.throw(
                "This member already has a membership during the selected dates!"
            )
          # get loan period and compute to_date by adding loan_period to from_date
        loan_period = frappe.db.get_single_value("Library Settings", "loan_period")
        self.to_date = frappe.utils.add_days(self.from_date, loan_period or 30)