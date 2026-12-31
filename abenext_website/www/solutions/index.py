from abenext_website.site_data import solutions
from abenext_website.website import base_context


def get_context(context):
	base_context(context, "/solutions", title="ERPNext solutions: finance, receivables, tax and websites | Abenext",
		description="Abenext products and ERPNext services combined around a business problem: finance automation, receivables, FBR tax compliance and your company website.")  # fmt: skip
	context.solutions = solutions()
	context.current = context.solutions[0]["slug"]
	return context
