from abenext_website.site_data import SERVICES
from abenext_website.website import base_context


def get_context(context):
	base_context(context, "/services", title="Services | Abenext",
		description="ERPNext implementation, customization, FBR e-invoicing, cloud hosting, and support and maintenance.")  # fmt: skip
	context.services = SERVICES
	return context
