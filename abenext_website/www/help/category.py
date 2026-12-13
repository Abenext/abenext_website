import frappe

from abenext_website import help as help_center
from abenext_website.website import base_context


def get_context(context):
	c = help_center.category(frappe.form_dict.get("category") or "")
	if not c:
		raise frappe.PageDoesNotExistError
	base_context(context, c.url, title=f"{c.title} help | Abenext", description=c.text)
	context.c = c
	context.groups = help_center.grouped(c.name)
	return context
