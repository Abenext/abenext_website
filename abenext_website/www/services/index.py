from abenext_website.site_data import service, services_grouped
from abenext_website.website import base_context


def get_context(context):
	base_context(context, "/services", title="Services | Abenext",
		description="ERPNext implementation, customization, FBR e-invoicing, cloud hosting, and support and maintenance.")  # fmt: skip
	names = {"build": ("Set up and build", "Getting ERPNext to fit your business."), "run": ("Connect and run", "Keeping it connected, hosted and looked after.")}
	context.groups = [(*names[g], [service(s["slug"]) for s in items]) for g, items in services_grouped().items()]
	return context
