import frappe

from abenext_website.portal_pages import money, setup

no_cache = 1


def get_context(context):
	portal = setup(context, "/portal/invoice", "Invoice | Abenext")
	try:
		context.update(portal.invoice_context(frappe.form_dict.get("name")))
	except (frappe.PermissionError, frappe.DoesNotExistError, frappe.ValidationError):
		raise frappe.PageDoesNotExistError from None
	context.money = money
	context.today = frappe.utils.nowdate()
	return context
