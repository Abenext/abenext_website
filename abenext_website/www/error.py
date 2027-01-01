"""The page for an unexpected error. Frappe's code decides who may see the technical details."""

from frappe.www import error as frappe_error

no_cache = 1


def get_context(context):
	return frappe_error.get_context(context)
