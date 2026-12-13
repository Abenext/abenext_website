from abenext_website import legal
from abenext_website.website import base_context


def get_context(context):
	base_context(context, "/legal", title="Legal | Abenext", description="Terms, privacy and the other policies that apply to Abenext's website, applications and services.")
	context.policies = legal.published()
	return context
