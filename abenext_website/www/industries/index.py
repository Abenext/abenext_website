from abenext_website.site_data import INDUSTRIES
from abenext_website.website import base_context, existing_images


def get_context(context):
	base_context(context, "/industries", title="Industries | Abenext",
		description="ERPNext set up for the processes, costing and reporting each sector depends on.")  # fmt: skip
	context.industries = INDUSTRIES
	context.abx_imgs = existing_images()
	return context
