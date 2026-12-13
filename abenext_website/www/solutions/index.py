from abenext_website.site_content import SOLUTIONS
from abenext_website.website import base_context


def get_context(context):
	base_context(context, "/solutions", title="ERPNext solutions: finance, receivables, tax and websites | Abenext",
		description="Abenext products and ERPNext services combined around a business problem: finance automation, receivables, FBR tax compliance and your company website.")  # fmt: skip
	context.solutions = [dict(s, url=f"/solutions/{s['slug']}", text=s["tagline"]) for s in SOLUTIONS]
	return context
