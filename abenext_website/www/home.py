from abenext_website.projects import KINDS, PROJECTS
from abenext_website.website import base_context, existing_images


def get_context(context):
	base_context(
		context,
		"/",
		title="Abenext | ERPNext implementation and AI for growing businesses",
		description="Abenext implements, customizes, hosts and supports ERPNext, integrates FBR e-invoicing, and builds AI tools such as bank reconciliation and audit checks into your ERP.",
	)
	context.abx_imgs = existing_images()
	context.abx_projects = PROJECTS
	context.abx_gallery = {
		p["slug"]: sorted(i for i in context.abx_imgs if i.startswith("projects/%s/" % p["slug"]))
		for p in PROJECTS
	}
	context.abx_kinds = KINDS
	return context
