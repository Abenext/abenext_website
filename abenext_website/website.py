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


def existing_images():
	"""Relative paths of photos under public/images, so pages only request files that exist."""
	base = os.path.join(_PUBLIC, "images")
	found = set()
	for folder, _dirs, files in os.walk(base):
		for f in files:
			if f.lower().endswith((".webp", ".jpg", ".jpeg", ".png")):
				found.add(os.path.relpath(os.path.join(folder, f), base).replace(os.sep, "/"))
	return found
