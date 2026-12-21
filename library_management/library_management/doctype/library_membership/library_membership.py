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