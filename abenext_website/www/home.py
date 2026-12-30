import frappe

from abenext_website.projects import KINDS, with_media
from abenext_website.website import base_context, existing_images


def get_context(context):
	base_context(
		context,
		"/",
		title="Abenext | ERPNext services and applications for Frappe",
		description="Abenext implements, customizes, integrates, hosts and supports ERPNext, and builds five applications for Frappe and ERPNext: Abenext AI, Connect, Engage, CRM and Studio.",
	)
	context.abx_imgs = existing_images()
	context.abx_projects = with_media(context.abx_imgs)
	context.abx_kinds = KINDS
	from abenext_website.site_content import PRODUCT_MODULES, SOLUTIONS
	from abenext_website.site_data import SERVICES, products

	context.abx_products = products()
	context.abx_modules = PRODUCT_MODULES
	context.abx_live = {p["product"]: p["available"] for p in context.abx_products}
	context.abx_products_lead = availability_sentence(context.abx_products)
	context.abx_services = SERVICES
	context.abx_solutions = [{"url": f"/solutions/{s['slug']}", "icon": s["icon"], "name": s["name"], "text": s["tagline"]} for s in SOLUTIONS]
	context.trial_days = 0
	if "abenext_server" in frappe.get_installed_apps():
		from abenext_server.customer_portal import portal

		context.trial_days = frappe.utils.cint(portal.settings().trial_days)
	return context


def availability_sentence(products):
	"""'Abenext AI, Connect and Engage are available. CRM and Studio are in development, …' from live statuses."""

	def join(names):
		return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]

	live = [p["name"] if i == 0 else p["name"].replace("Abenext ", "") for i, p in enumerate(x for x in products if x["available"])]
	dev = [p["name"].replace("Abenext ", "") for p in products if not p["available"]]
	parts = []
	if live:
		parts.append(f"{join(live)} {'is' if len(live) == 1 else 'are'} available")
	if dev:
		parts.append(f"{join(dev)} {'is' if len(dev) == 1 else 'are'} in development")
	return ". ".join(x[0].upper() + x[1:] for x in parts) + ", and each page says exactly what's ready."
