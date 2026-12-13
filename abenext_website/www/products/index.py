from abenext_website.site_data import products
from abenext_website.website import base_context


def get_context(context):
	base_context(context, "/products", title="Products | Abenext",
		description="Abenext AI, Connect, Engage, CRM and Studio: applications for ERPNext, one licence per application, per site.")  # fmt: skip
	context.products = products()
	return context
