import os

import frappe

_PUBLIC = os.path.join(os.path.dirname(__file__), "public")


def asset_version():
	"""Changes whenever abx.css or abx.js changes, so browsers fetch the new files."""
	stamp = 0
	for rel in ("css/abx.css", "js/abx.js"):
		try:
			stamp = max(stamp, int(os.path.getmtime(os.path.join(_PUBLIC, rel))))
		except OSError:
			pass
	return str(stamp or 1)


def base_context(context, path, title=None, description=None):
	context.abx_v = asset_version()
	context.abx_year = frappe.utils.now_datetime().year
	context.abx_path = path
	if title:
		context.abx_title = title
	if description:
		context.abx_description = description
	return context
