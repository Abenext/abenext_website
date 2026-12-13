import frappe

from abenext_website.projects import with_media
from abenext_website.site_data import INDUSTRIES, SERVICES, industry
from abenext_website.website import base_context, existing_images


def get_context(context):
	i = industry(frappe.form_dict.get("slug") or "")
	if not i:
		raise frappe.PageDoesNotExistError
	base_context(context, f"/industries/{i['slug']}", title=f"ERPNext for {i['name'].lower()} | Abenext", description=i["text"])
	context.i = i
	context.abx_imgs = existing_images()
	projects = {p["slug"]: p for p in with_media(context.abx_imgs)}
	context.projects = [projects[s] for s in i["projects"] if s in projects]
	context.services = SERVICES[:3]
	context.others = [x for x in INDUSTRIES if x["slug"] != i["slug"]]
	return context
