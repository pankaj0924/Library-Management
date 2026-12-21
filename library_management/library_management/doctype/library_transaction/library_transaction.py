# Copyright (c) 2026, Pankaj and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class LibraryTransaction(Document):
	pass
import frappe
from frappe.model.document import Document


class LibraryTransaction(Document):
    def validate(self):
        status = frappe.db.get_value("Article", self.article, "status")
        if self.type == "Issued" and status == "Issued":
            frappe.throw("This article is already issued")
        if self.type != "Issued" and status == "Available":
            frappe.throw("This article has not been issued")

    def on_submit(self):
        self.set_article_status("Issued" if self.type == "Issued" else "Available")

    def on_cancel(self):
        self.set_article_status("Available" if self.type == "Issued" else "Issued")

    def set_article_status(self, status):
        frappe.db.set_value("Article", self.article, "status", status)