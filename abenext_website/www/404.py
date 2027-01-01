"""Page not found, with the website's own menu."""

from abenext_website.website import base_context


def get_context(context):
	context.http_status_code = 404
	base_context(context, "/404", title="Page not found | Abenext", description="This page doesn't exist.")
	return context
