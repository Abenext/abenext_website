import frappe

from abenext_website import help as help_center
from abenext_website.website import base_context


def get_context(context):
	base_context(context, "/releases", title="Release notes | Abenext", description="What changed in each version of Abenext applications.")
	groups = []
	for c in help_center.categories():
		notes = help_center.latest_release_notes(c.name, limit=3, content=True)
		if notes:
			groups.append(frappe._dict(category=c, notes=notes))
	context.groups = groups
	return context
