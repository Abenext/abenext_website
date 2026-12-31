"""Site structure: navigation, product availability, related links and the new pages."""

import frappe
from frappe.tests.utils import FrappeTestCase

from abenext_website import site_data
from abenext_website.site_content import PRODUCT_PAGES, SERVICE_PAGES, SOLUTIONS


class TestArchitecture(FrappeTestCase):
	def test_every_product_service_and_solution_has_page_content(self):
		self.assertEqual({p["slug"] for p in site_data.PRODUCTS}, set(PRODUCT_PAGES))
		self.assertEqual({s["slug"] for s in site_data.SERVICES}, set(SERVICE_PAGES))
		for s in SOLUTIONS:
			self.assertIsNotNone(site_data.solution(s["slug"]))

	def test_every_service_has_its_full_page_content(self):
		from abenext_website.service_details import SERVICE_DETAILS

		self.assertEqual({s["slug"] for s in site_data.SERVICES}, set(SERVICE_DETAILS))
		for slug in SERVICE_DETAILS:
			s = site_data.service(slug)
			for key in ("overview", "signs", "covers", "needs", "gets", "faq", "steps", "points"):
				self.assertTrue(s.get(key), f"{slug}: {key}")

	def test_related_slugs_all_resolve(self):
		"""A typo in a related slug would silently drop a link; every slug must exist."""
		kinds = {"services": "service", "solutions": "solution", "industries": "industry", "products": "product", "related": "service"}
		pages = list(PRODUCT_PAGES.values()) + list(SERVICE_PAGES.values()) + SOLUTIONS
		for page in pages:
			for key, kind in kinds.items():
				slugs = page.get(key) or []
				self.assertEqual(len(site_data.links(kind, slugs)), len(slugs), f"{key}: {slugs}")

	def test_unreleased_products_are_labelled_in_development(self):
		for p in site_data.products():
			self.assertEqual(p["status_label"], "Available" if p["available"] else "In development")
			if not p["available"]:
				self.assertTrue(p.get("planned"), f"{p['slug']} needs a planned list instead of released features")

	def test_navigation_groups_every_service_once(self):
		nav = site_data.nav()
		grouped = [it["url"] for _, items in nav["service_groups"] for it in items]
		self.assertEqual(sorted(grouped), sorted(f"/services/{s['slug']}" for s in site_data.SERVICES))
		self.assertEqual(len(nav["products"]), 5)

	def test_enquiry_accepts_new_service_interests(self):
		from abenext_website.api import INTERESTS

		for slug in ("frappe-development", "erpnext-integrations", "erpnext-data-migration"):
			self.assertIn(slug, INTERESTS)

	def test_unknown_solution_is_not_found(self):
		self.assertIsNone(site_data.solution("no-such-solution"))


class TestSeoRoutes(FrappeTestCase):
	def test_sitemap_lists_every_website_page_once(self):
		from abenext_website.www.sitemap import website_routes

		routes = website_routes()
		self.assertEqual(len(routes), len(set(routes)))
		for expected in ("", "solutions", "resources", "releases", "products/abenext-ai", "services/frappe-development",
				"solutions/finance-automation", "industries/pharma"):  # fmt: skip
			self.assertIn(expected, routes)
		for private in ("portal", "checkout", "login"):
			self.assertNotIn(private, routes)

	def test_robots_points_to_sitemap_and_keeps_private_pages_out(self):
		from abenext_website.www import robots

		txt = robots.get_context(frappe._dict())["robots_txt"]
		if frappe.db.get_single_value("Website Settings", "robots_txt"):
			self.skipTest("This site has its own robots.txt in Website Settings")
		self.assertIn("Sitemap: ", txt)
		for path in ("/app", "/api/", "/portal", "/checkout"):
			self.assertIn(f"Disallow: {path}", txt)

	def test_old_release_notes_links_redirect(self):
		redirects = {r["source"]: r["target"] for r in frappe.get_hooks("website_redirects")}
		self.assertEqual(redirects.get(r"/release-notes"), "/releases")
		self.assertEqual(redirects.get(r"/release-notes/(.*)"), r"/releases/\1")


class TestStatusWording(FrappeTestCase):
	def test_products_lead_follows_statuses(self):
		from abenext_website.www.home import availability_sentence

		rows = [{"name": "Abenext AI", "available": True}, {"name": "Abenext Connect", "available": True},
			{"name": "Abenext CRM", "available": False}]  # fmt: skip
		self.assertEqual(availability_sentence(rows),
			"Abenext AI and Connect are available. CRM is in development, and each page says exactly what's ready.")  # fmt: skip
		self.assertEqual(availability_sentence(rows[:1]), "Abenext AI is available, and each page says exactly what's ready.")

	def test_product_titles_follow_statuses(self):
		from abenext_website.www.products.product import product_title

		self.assertEqual(product_title({"slug": "connect", "name": "Abenext Connect", "available": True}),
			"Abenext Connect: customer portal and WhatsApp for ERPNext")  # fmt: skip
		self.assertEqual(product_title({"slug": "crm", "name": "Abenext CRM", "available": False}),
			"Abenext CRM: sales pipeline for Frappe (in development)")  # fmt: skip
		self.assertEqual(product_title({"slug": "new", "name": "New", "available": False}), "New | Abenext (in development)")
