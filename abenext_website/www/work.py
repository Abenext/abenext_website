from abenext_website.projects import KINDS, with_media
from abenext_website.website import base_context, existing_images


def get_context(context):
	base_context(
		context,
		"/work",
		title="Our work: ERPNext projects | Abenext",
		description="ERPNext implementations and custom apps by Abenext, step by step: yarn dyeing, aluminium, textiles, poultry, pharma, printing and more.",
	)
	context.abx_imgs = existing_images()
	context.abx_projects = with_media(context.abx_imgs)
	context.abx_kinds = KINDS
	return context
