"""XML sitemap: Frappe's own entries (Help articles and other published documents) plus the website's pages.

Frappe's sitemap leaves out pages served by route rules (products, services, solutions, industries, projects),
so they are listed here. Account, checkout and login pages are left out on purpose.
"""

from urllib.parse import quote

import frappe
from frappe.utils import get_url, nowdate

no_cache = 1
base_template_path = "www/sitemap.xml"

STATIC = [
	"", "products", "services", "solutions", "industries", "work", "pricing", "help", "downloads",
	"releases", "resources", "about", "contact", "support", "security", "status", "legal",
]  # fmt: skip


def website_routes():
	"""Routes of the website's own pages, without the leading slash, in sitemap order."""
	from abenext_website import help as help_center
	from abenext_website import legal
	from abenext_website.projects import with_media
	from abenext_website.site_content import SOLUTIONS
	from abenext_website.site_data import INDUSTRIES, PRODUCTS, SERVICES
	from abenext_website.website import existing_images

	routes = [r for r in STATIC if r != "pricing" or "abenext_server" in frappe.get_installed_apps()]
	routes += [f"products/{p['slug']}" for p in PRODUCTS]
	routes += [f"services/{s['slug']}" for s in SERVICES]
	routes += [f"solutions/{s['slug']}" for s in SOLUTIONS]
	routes += [f"industries/{i['slug']}" for i in INDUSTRIES]
	routes += [f"work/{p['slug']}" for p in with_media(existing_images())]
	for c in help_center.categories():
		if c.articles:
			routes.append(c.url.lstrip("/"))
		if help_center.latest_release_notes(c.name, limit=1):
			routes.append(f"releases/{c.slug}")
	routes += [p["url"].lstrip("/") for p in legal.published()]
	return routes


def get_context(context):
	from frappe.www import sitemap as frappe_sitemap

	today = nowdate()
	links = [{"loc": get_url(quote(r.encode("utf-8"))) if r else get_url("/"), "lastmod": today} for r in website_routes()]
	seen = {link["loc"] for link in links}
	for link in frappe_sitemap.get_context(context)["links"]:
		if link["loc"] not in seen:
			seen.add(link["loc"])
			links.append(link)
	return {"links": links}
