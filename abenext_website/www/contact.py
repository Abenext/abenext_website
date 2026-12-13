import frappe

from abenext_website.website import base_context

no_cache = 1


def get_context(context):
	base_context(
		context,
		"/contact",
		title="Book a consultation | Abenext",
		description="Tell us about your business and what you need from ERPNext. Our team will reply by email.",
	)
	try:
		context.csrf_token = frappe.sessions.get_csrf_token()
	except Exception:
		context.csrf_token = ""
	from abenext_website.api import INTERESTS

	context.interests = list(INTERESTS.items())
	context.interest = (frappe.form_dict.get("interest") or "").strip()
	return context
