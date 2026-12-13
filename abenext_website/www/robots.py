"""robots.txt: Website Settings > Robots Txt when filled in, otherwise a default that keeps crawlers out of
Desk, the API and account pages, and points them to the sitemap."""

import frappe
from frappe.utils import get_url

base_template_path = "www/robots.txt"

DEFAULT = """User-agent: *
Disallow: /app
Disallow: /api/
Disallow: /portal
Disallow: /checkout
Disallow: /login
Disallow: /update-password

Sitemap: {sitemap}
"""


def get_context(context):
	custom = frappe.db.get_single_value("Website Settings", "robots_txt")
	return {"robots_txt": custom or DEFAULT.format(sitemap=get_url("/sitemap.xml"))}
