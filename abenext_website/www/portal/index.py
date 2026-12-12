import frappe

from abenext_website.portal_pages import money, setup

no_cache = 1


def get_context(context):
	portal = setup(context, "/portal", "Your account | Abenext")
	context.update(portal.portal_context())
	context.money = money
	context.today = frappe.utils.getdate()
	if not context.customer:
		context.countries = frappe.get_all("Country", pluck="name", order_by="name")
	return context
