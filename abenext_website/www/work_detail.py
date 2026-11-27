import frappe

from abenext_website.projects import KINDS, get_project, with_media
from abenext_website.website import base_context, existing_images


def get_context(context):
	slug = (frappe.form_dict.get("slug") or "").strip().lower()
	imgs = existing_images()
	project = get_project(slug, imgs)
	if not project:
		raise frappe.PageDoesNotExistError
	base_context(
		context,
		"/work/" + slug,
		title="%s | Abenext" % project["title"],
		description=project["challenge"][:155],
	)
	context.abx_imgs = imgs
	context.abx_project = project
	context.abx_kinds = KINDS
	others = [p for p in with_media(imgs) if p["slug"] != slug]
	context.abx_others = others[:3]
	return context
