import frappe

from abenext_website.projects import PROJECTS
from abenext_website.site_data import INDUSTRIES, SERVICES, links, service
from abenext_website.website import base_context

TITLES = {
	"erpnext-implementation": "ERPNext implementation services | Abenext",
	"erpnext-customization": "ERPNext customization services | Abenext",
	"frappe-development": "Frappe development services | Abenext",
	"erpnext-data-migration": "ERPNext data migration services | Abenext",
	"erpnext-integrations": "ERPNext API integration services | Abenext",
	"fbr-e-invoicing": "FBR digital invoicing integration for ERPNext | Abenext",
	"cloud-hosting": "ERPNext cloud hosting | Abenext",
	"support": "ERPNext support and maintenance | Abenext",
}


def get_context(context):
	s = service(frappe.form_dict.get("slug") or "")
	if not s:
		raise frappe.PageDoesNotExistError
	base_context(context, f"/services/{s['slug']}", title=TITLES.get(s["slug"], f"{s['name']} | Abenext"), description=s["intro"][:300])
	context.s = s
	by_slug = {p["slug"]: p for p in PROJECTS}
	context.projects = [by_slug[x] for x in s.get("projects") or [] if x in by_slug]
	context.rel_services = links("service", s.get("related") or [])
	context.rel_products = links("product", s.get("products") or [])
	used = [i["slug"] for i in INDUSTRIES if set(i.get("projects") or []) & set(s.get("projects") or [])]
	context.rel_industries = links("industry", used)
	return context
