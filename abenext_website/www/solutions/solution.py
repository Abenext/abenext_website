import frappe

from abenext_website.site_data import links, solution
from abenext_website.website import base_context


def get_context(context):
	s = solution(frappe.form_dict.get("slug") or "")
	if not s:
		raise frappe.PageDoesNotExistError
	base_context(context, f"/solutions/{s['slug']}", title=f"{s['name']} for ERPNext | Abenext", description=s["intro"][:300])
	context.s = s
	context.rel_products = links("product", s["products"])
	context.rel_services = links("service", s["services"])
	context.rel_industries = links("industry", s["industries"])
	context.interest = s["services"][0] if s["services"] else None
	return context
