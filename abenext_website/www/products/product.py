import frappe

from abenext_website.site_content import HELP_IMG, PRODUCT_MODULES
from abenext_website.site_data import PRODUCTS, links, product
from abenext_website.website import base_context


def get_context(context):
	p = product(frappe.form_dict.get("slug") or "")
	if not p:
		raise frappe.PageDoesNotExistError
	base_context(context, p["url"], title=product_title(p), description=(p.get("positioning") or p["summary"])[:300])
	context.p = p
	context.help_img = HELP_IMG
	context.modules = PRODUCT_MODULES
	context.rel_services = links("service", p.get("services") or [])
	context.rel_solutions = links("solution", p.get("solutions") or [])
	context.rel_industries = links("industry", p.get("industries") or [])
	context.rel_products = links("product", [x["slug"] for x in PRODUCTS if x["slug"] != p["slug"]])
	context.guides = []
	context.help = None
	context.notes = []
	try:
		from abenext_website import help as help_center

		cat = help_center.category(p["slug"])
		if cat and cat.articles:
			context.help = cat
			context.guides = help_center.articles_by_slug(cat.name, p.get("help") or [])
			context.notes = help_center.latest_release_notes(cat.name, limit=3)
	except Exception:
		frappe.log_error(title="Abenext website: Help Center unavailable on a product page")
	context.trial_days = 0
	if "abenext_server" in frappe.get_installed_apps():
		from abenext_server.customer_portal import portal

		context.trial_days = frappe.utils.cint(portal.settings().trial_days)
	context.interest = p["product"].replace("_", "-")
	return context


TITLES = {
	"abenext-ai": "Abenext AI: AI bank reconciliation and audit checks for ERPNext",
	"connect": "Abenext Connect: customer portal and WhatsApp for ERPNext",
	"engage": "Abenext Engage: calls and customer conversations for ERPNext",
	"crm": "Abenext CRM: sales pipeline for Frappe",
	"studio": "Abenext Studio: website builder and CMS for Frappe",
}


def product_title(p):
	"""Search engine title; "(in development)" follows the product's release status in Desk, like the page."""
	title = TITLES.get(p["slug"], f"{p['name']} | Abenext")
	return title if p.get("available") else f"{title} (in development)"
