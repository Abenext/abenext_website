import frappe

from abenext_website import help as help_center
from abenext_website.website import base_context


def get_context(context):
	c = help_center.category(frappe.form_dict.get("category") or "")
	notes = help_center.latest_release_notes(c.name, limit=100, content=True) if c else []
	if not notes:
		raise frappe.PageDoesNotExistError
	base_context(context, f"/releases/{c.slug}", title=f"{c.title} release notes | Abenext", description=f"What changed in each version of {c.title}.")
	context.c, context.notes = c, notes
	return context
