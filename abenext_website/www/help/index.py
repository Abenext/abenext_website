import frappe

from abenext_website import help as help_center
from abenext_website.site_content import PRODUCT_PAGES
from abenext_website.website import base_context

no_cache = 1


def get_context(context):
	q = (frappe.form_dict.get("q") or "").strip()[:100]
	base_context(context, "/help", title=("Search: " + q + " | Abenext Help Center") if q else "Help Center | Abenext",
		description="Guides, settings, troubleshooting and answers for Abenext AI, Connect, Engage, CRM and Studio.")  # fmt: skip
	context.q = q
	context.results = help_center.search(q) if q else []
	cats = help_center.categories()
	context.products = [c for c in cats if c.product]
	for c in context.products:
		# The guides chosen for the product page; otherwise the category's first ones, without release notes
		c.first = help_center.articles_by_slug(c.name, (PRODUCT_PAGES.get(c.slug) or {}).get("help") or [])[:3]
		if c.articles and not c.first:
			c.first = [a for a in help_center.articles(c.name) if a.section_key != "release-notes"][:3]
	context.general = next((c for c in cats if not c.product), None)
	context.general_articles = help_center.articles(context.general.name)[:8] if context.general else []
	if q:
		context.metatags = {"robots": "noindex"}
	return context
