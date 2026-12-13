from abenext_website.website import base_context


def get_context(context):
	base_context(context, "/support", title="Support | Abenext",
		description="How to get help with Abenext applications and services, and what to include in your request.")  # fmt: skip
	from abenext_website import legal

	context.support_policy = any(p.slug == "support-policy" for p in legal.published())
	return context
