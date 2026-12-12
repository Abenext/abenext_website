import frappe

from abenext_website.portal_pages import money, setup

no_cache = 1


def get_context(context):
	portal = setup(context, "/portal/subscribe", "Choose a product | Abenext")
	data = portal.portal_context()
	if not data.get("customer"):
		frappe.local.flags.redirect_location = "/portal"
		raise frappe.Redirect
	context.update(data)
	context.money = money
	context.terms = portal.terms_links()
	context.request_id = frappe.generate_hash(length=24)
	context.selected = (frappe.form_dict.get("product") or "").strip()
	context.site_by_product = {lic["product"]: lic["site_domain"] for lic in data["licences"]}
	return context
