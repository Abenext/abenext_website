from abenext_website.projects import KINDS, with_media
from abenext_website.website import base_context, existing_images


def get_context(context):
	base_context(
		context,
		"/",
		title="Abenext | ERPNext implementation and AI for growing businesses",
		description="Abenext implements, customizes, hosts and supports ERPNext, integrates FBR e-invoicing, and builds AI tools such as bank reconciliation and audit checks into your ERP.",
	)
	context.abx_imgs = existing_images()
	context.abx_projects = with_media(context.abx_imgs)
	context.abx_kinds = KINDS
	from abenext_website.site_data import products

	context.abx_live = {p["product"]: p["available"] for p in products()}
	return context
