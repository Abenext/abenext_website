from abenext_website.site_data import products
from abenext_website.website import base_context


def get_context(context):
	base_context(context, "/about", title="About Abenext",
		description="Abenext Pvt. Ltd. works on ERPNext and Frappe every day: implementations, custom apps, hosting, support and our own AI tools.")  # fmt: skip
	context.products = products()
	return context
