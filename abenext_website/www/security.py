from abenext_website.website import base_context


def get_context(context):
	base_context(context, "/security", title="Security | Abenext",
		description="How Abenext applications protect licences, signed requests and your data, and how to report a security issue.")  # fmt: skip
	return context
