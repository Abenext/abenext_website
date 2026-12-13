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


SITE_DEFAULTS = {
	"hero_eyebrow": "ERPNext partner",
	"hero_first_line": "Your business,",
	"hero_words": "connected.\nautomated.\nin control.\nFBR-ready.",
	"hero_accent": "Intelligence",
	"hero_last": "built in.",
	"hero_lead": "Abenext implements, customizes, hosts and supports ERPNext, and adds AI tools that reconcile banks, catch errors and follow up on payments inside the ERP you already use.",
	"contact_email": "",
	"contact_phone": "",
	"contact_whatsapp": "",
	"contact_address": "",
	"footer_text": "ERPNext implementation, customization, hosting and support, with AI built into the system you already use.",
	"linkedin_url": "",
	"github_url": "https://github.com/Abenext",
}


def site_settings():
	"""Values from Abenext Website Settings, falling back to the built-in text for anything left empty."""
	data = dict(SITE_DEFAULTS)
	try:
		if frappe.db.table_exists("Singles") and frappe.db.exists("DocType", "Abenext Website Settings"):
			doc = frappe.get_cached_doc("Abenext Website Settings")
			for key in data:
				val = (doc.get(key) or "").strip() if isinstance(doc.get(key), str) else doc.get(key)
				if val:
					data[key] = val
				elif key.startswith("contact_") or key == "linkedin_url":
					data[key] = ""
	except Exception:
		pass
	data["hero_word_list"] = [w.strip() for w in (data["hero_words"] or "").splitlines() if w.strip()] or ["connected."]
	data["whatsapp_link"] = ("https://wa.me/" + "".join(ch for ch in data["contact_whatsapp"] if ch.isdigit())) if data["contact_whatsapp"] else ""
	return frappe._dict(data)


def base_context(context, path, title=None, description=None):
	context.abx_site = site_settings()
	context.abx_v = asset_version()
	context.abx_year = frappe.utils.now_datetime().year
	context.abx_path = path
	from abenext_website.site_data import nav

	context.abx_nav = nav()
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
