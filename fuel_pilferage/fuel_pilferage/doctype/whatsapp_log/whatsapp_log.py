# Copyright (c) 2025, Vishwa and Contributors
# See license.txt

import json

import frappe
from frappe import _
from frappe.model.document import Document

from datetime import datetime, timedelta


class WhatsAppLog(Document):
    def before_validate(self):
        if not self.date:
            today = datetime.now()
            self.date = today


@frappe.whitelist(allow_guest=True)
def whatsapp_log_endpoint():
    try:
        data = frappe.request.get_data(as_text=True)
        today = datetime.now()
        log_dict = {
            "doctype": "WhatsApp Log",
        "sid": body.get("sid", ""),
        "message": body.get("message", ""),
        "payload": data,
    }
        doc = frappe.get_doc(log_dict)
        doc.save(ignore_permissions=True)
        return doc.name
    except Exception as e:
        frappe.log_error("Whatsapp API", str(e))
    finally:
        frappe.db.commit()
