import frappe

from abenext_website.projects import with_media
from abenext_website.site_content import PRODUCT_PAGES, SERVICE_PAGES, SOLUTIONS
from abenext_website.site_data import INDUSTRIES, SERVICES, industry, links
from abenext_website.website import base_context, existing_images


def get_context(context):
	i = industry(frappe.form_dict.get("slug") or "")
	if not i:
		raise frappe.PageDoesNotExistError
	base_context(context, f"/industries/{i['slug']}", title=f"ERPNext for {i['name'].lower().replace('fmcg', 'FMCG')} | Abenext", description=i["text"])
	context.i = i
	context.abx_imgs = existing_images()
	projects = {p["slug"]: p for p in with_media(context.abx_imgs)}
	context.projects = [projects[s] for s in i["projects"] if s in projects]
	mine = set(i["projects"])
	used = [x["slug"] for x in SERVICES if mine & set(SERVICE_PAGES.get(x["slug"], {}).get("projects") or [])]
	context.services = [x for x in SERVICES if x["slug"] in (used or ["erpnext-implementation", "erpnext-customization", "support"])]
	context.rel_products = links("product", [k for k, v in PRODUCT_PAGES.items() if i["slug"] in (v.get("industries") or [])])
	context.rel_solutions = links("solution", [x["slug"] for x in SOLUTIONS if i["slug"] in x["industries"]])
	context.others = [x for x in INDUSTRIES if x["slug"] != i["slug"]]
	return context
