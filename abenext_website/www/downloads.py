from abenext_website.site_data import AI_VERSION, products
from abenext_website.website import base_context


def get_context(context):
	base_context(context, "/downloads", title="Downloads | Abenext",
		description="Install Abenext AI from GitHub, and how to get Abenext's licensed applications.")  # fmt: skip
	context.products = products()
	context.abx_ai_version = AI_VERSION
	from abenext_website import help as help_center

	cats = {c.slug: c for c in help_center.categories()}
	context.has_help = {slug for slug, c in cats.items() if c.articles}
	context.has_notes = {slug for slug, c in cats.items() if help_center.latest_release_notes(c.name, limit=1)}
	return context
