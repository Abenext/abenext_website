"""What the email templates in templates/emails need. They replace Frappe's templates of the same name, because
Frappe looks for a template in the apps installed after it first."""

import frappe


def abx_email_contact() -> dict:
	"""The public email address and phone number for the signature, as shown in the website's footer."""
	from abenext_website.website import site_settings

	site = site_settings()
	return frappe._dict(email=(site.get("contact_email") or "").strip(), phone=(site.get("contact_phone") or "").strip())
