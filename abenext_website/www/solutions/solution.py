import frappe

from abenext_website.site_data import solutions
from abenext_website.website import base_context


def get_context(context):
	context.solutions = solutions()
	s = next((x for x in context.solutions if x["slug"] == frappe.form_dict.get("slug")), None)
	if not s:
		raise frappe.PageDoesNotExistError
	base_context(context, s["url"], title=s["page_title"], description=s["intro"][:300])
	context.s, context.current = s, s["slug"]
	return context
