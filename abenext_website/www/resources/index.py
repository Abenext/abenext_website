import frappe

from abenext_website.site_data import RESOURCES
from abenext_website.website import base_context

START_HERE = ("what-is-abenext-ai", "install", "getting-started", "connect-your-licence", "reconcile-a-bank-statement")


def get_context(context):
	base_context(context, "/resources", title="Resources: help, downloads and release notes | Abenext",
		description="Guides, downloads, release notes, system status, support and security information for Abenext applications.")  # fmt: skip
	context.by_url = {u: {"url": u, "icon": ic, "name": n, "text": t} for u, ic, n, t in RESOURCES}
	context.help_cats, context.guides, context.notes = [], [], []
	try:
		from abenext_website import help as help_center

		context.help_cats = [c for c in help_center.categories() if c.articles]
		ai = next((c for c in context.help_cats if c.slug == "abenext-ai"), None)
		if ai:
			context.guides = help_center.articles_by_slug(ai.name, START_HERE)
		for c in context.help_cats:
			context.notes += help_center.latest_release_notes(c.name, limit=3)
		context.notes = context.notes[:3]
	except Exception:
		frappe.log_error(title="Abenext website: Help Center unavailable on the resources page")
	return context
