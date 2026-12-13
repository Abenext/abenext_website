from abenext_website.site_data import RESOURCES
from abenext_website.website import base_context


def get_context(context):
	base_context(context, "/resources", title="Resources: help, downloads and release notes | Abenext",
		description="Guides, downloads, release notes, system status, support and security information for Abenext applications.")  # fmt: skip
	context.resources = [{"url": u, "icon": ic, "name": n, "text": t} for u, ic, n, t in RESOURCES]
	return context
