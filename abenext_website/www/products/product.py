import frappe

from abenext_website.site_data import INDUSTRIES, product
from abenext_website.website import base_context


def get_context(context):
	p = product(frappe.form_dict.get("slug") or "")
	if not p:
		raise frappe.PageDoesNotExistError
	base_context(context, p["url"], title=f"{p['name']} | Abenext", description=p["summary"][:300])
	context.p = p
	context.help = None
	context.notes = []
	try:
		from abenext_website import help as help_center

		cat = help_center.category(p["slug"])
		if cat and cat.articles:
			context.help = cat
			context.notes = help_center.latest_release_notes(cat.name, limit=3)
	except Exception:
		frappe.log_error(title="Abenext website: Help Center unavailable on a product page")
	context.trial_days = 0
	if "abenext_server" in frappe.get_installed_apps():
		from abenext_server.customer_portal import portal

		context.trial_days = frappe.utils.cint(portal.settings().trial_days)
	context.interest = p["product"].replace("_", "-")
	return context
