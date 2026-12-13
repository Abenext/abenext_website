import frappe
from frappe.utils import getdate

from abenext_website import legal
from abenext_website.website import base_context

no_cache = 1


def get_context(context):
	preview = legal.can_preview()
	doc = legal.get(frappe.form_dict.get("policy") or "", preview=preview)
	if not doc:
		raise frappe.PageDoesNotExistError
	base_context(context, f"/legal/{doc.slug}", title=f"{doc.title} | Abenext", description=doc.summary or doc.title)
	context.doc = doc
	context.draft = doc.status != "Published"
	context.effective = getdate(doc.effective_date).strftime("%-d %B %Y") if doc.effective_date else ""
	context.others = [p for p in legal.published() if p.slug != doc.slug]
	if context.draft:
		context.metatags = {"robots": "noindex"}
	return context
