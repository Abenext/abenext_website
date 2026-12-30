from abenext_website.projects import with_media
from abenext_website.site_data import INDUSTRIES
from abenext_website.website import base_context, existing_images


def get_context(context):
	base_context(context, "/industries", title="Industries | Abenext",
		description="ERPNext set up for the processes, costing and reporting each sector depends on.")  # fmt: skip
	context.abx_imgs = existing_images()
	projects = {p["slug"]: p for p in with_media(context.abx_imgs)}
	# The first of an industry's projects that is on the website shows how the work runs.
	context.industries = [dict(i, project=next((projects[s] for s in i["projects"] if s in projects), None)) for i in INDUSTRIES]
	return context
