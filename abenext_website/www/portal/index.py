import frappe

from abenext_website.portal_pages import money, setup
from abenext_website.site_data import PRODUCTS

no_cache = 1


def get_context(context):
	portal = setup(context, "/portal", "Your account | Abenext")
	context.update(portal.portal_context())
	context.money = money
	context.today = frappe.utils.getdate()
	context.days_left = lambda date: frappe.utils.date_diff(date, context.today) if date else -1
	context.product_icons = {p["product"]: p["icon"] for p in PRODUCTS}
	context.is_staff = frappe.get_cached_value("User", frappe.session.user, "user_type") == "System User"
	if not context.customer:
		context.countries = frappe.get_all("Country", pluck="name", order_by="name")
		context.reg_policies = portal.required_policies("Registration")
	return context
