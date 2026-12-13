import re

import frappe
from frappe import _
from frappe.rate_limiter import rate_limit
from frappe.utils import cstr, escape_html, validate_email_address

INTERESTS = {
	"erpnext-implementation": "ERPNext implementation",
	"erpnext-customization": "ERPNext customization",
	"frappe-development": "Frappe development",
	"erpnext-data-migration": "ERPNext data migration",
	"erpnext-integrations": "ERPNext integrations and API",
	"fbr-e-invoicing": "FBR e-invoicing",
	"cloud-hosting": "Cloud hosting for ERPNext",
	"support": "Support and maintenance",
	"abenext-ai": "Abenext AI",
	"abenext-connect": "Abenext Connect",
	"abenext-engage": "Abenext Engage",
	"abenext-crm": "Abenext CRM",
	"abenext-studio": "Abenext Studio",
	"other": "Something else",
}


def _clean(value, limit):
	return cstr(value).strip()[:limit]


@frappe.whitelist(allow_guest=True, methods=["POST"])
@rate_limit(limit=5, seconds=60 * 60)
def submit_enquiry(full_name=None, email=None, company=None, phone=None, country=None,
		interest=None, message=None, website=None):
	# Honeypot: people never see this field, bots fill it. Pretend success.
	if cstr(website).strip():
		return {"ok": True}

	full_name = _clean(full_name, 140)
	email = _clean(email, 140).lower()
	company = _clean(company, 140)
	phone = re.sub(r"[^\d+\-() ]", "", _clean(phone, 40))
	country = _clean(country, 100)
	interest = INTERESTS.get(_clean(interest, 40), "")
	message = _clean(message, 5000)

	if not full_name:
		frappe.throw(_("Please enter your name."))
	if not email or not validate_email_address(email):
		frappe.throw(_("Please enter a valid email address."))
	if not message:
		frappe.throw(_("Please tell us a little about what you need."))

	note = "<br>".join(escape_html(x) for x in [
		"Website enquiry",
		f"Interest: {interest or '-'}",
		f"Company: {company or '-'}",
		f"Phone: {phone or '-'}",
		f"Country: {country or '-'}",
		"",
		message,
	]).replace("\n", "<br>")

	existing = frappe.db.get_value("Lead", {"email_id": email}, "name")
	if existing:
		lead = frappe.get_doc("Lead", existing)
	else:
		first, _sep, last = full_name.partition(" ")
		lead = frappe.new_doc("Lead")
		lead.first_name = first
		lead.last_name = last
		lead.email_id = email
		lead.company_name = company
		if phone:
			lead.mobile_no = phone
		if country and frappe.db.exists("Country", country):
			lead.country = country
		if frappe.db.exists("Lead Source", "Website"):
			lead.source = "Website"
		lead.flags.ignore_permissions = True
		lead.flags.ignore_mandatory = True
		lead.insert()

	lead.add_comment("Comment", note)
	frappe.db.commit()
	return {"ok": True}
