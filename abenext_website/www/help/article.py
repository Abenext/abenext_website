import frappe

from abenext_website import help as help_center
from abenext_website.website import base_context


def get_context(context):
	cat, slug = frappe.form_dict.get("category") or "", frappe.form_dict.get("article") or ""
	c = help_center.category(cat)
	doc = help_center.article(f"help/{cat}/{slug}") if c else None
	if not doc or doc.category != c.name:
		raise frappe.PageDoesNotExistError
	base_context(context, "/" + doc.route, title=f"{doc.title} | {c.title} help", description=(doc.abx_summary or doc.title)[:300])
	context.c, context.doc = c, doc
	try:
		context.csrf_token = frappe.sessions.get_csrf_token()
	except Exception:
		context.csrf_token = ""
	context.body, context.toc = help_center.with_toc(doc.content)
	context.related = help_center.related(doc)
	context.verified = help_center.verified_label(doc.abx_verified_on)
	context.section_key = help_center.SECTION_BY_LABEL.get(doc.abx_section, "")
	# next/previous in the category's reading order
	flat = [a for g in help_center.grouped(c.name) for a in g.articles]
	idx = next((i for i, a in enumerate(flat) if a.name == doc.name), None)
	context.prev = flat[idx - 1] if idx else None
	context.next = flat[idx + 1] if idx is not None and idx + 1 < len(flat) else None
	return context
