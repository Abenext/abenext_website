import frappe

from abenext_website.site_data import SERVICES, service
from abenext_website.website import base_context


def get_context(context):
	s = service(frappe.form_dict.get("slug") or "")
	if not s:
		raise frappe.PageDoesNotExistError
	base_context(context, f"/services/{s['slug']}", title=f"{s['name']} | Abenext", description=s["intro"][:300])
	context.s = s
	context.others = [x for x in SERVICES if x["slug"] != s["slug"]]
	return context
