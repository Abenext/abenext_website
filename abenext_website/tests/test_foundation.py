"""Help Center, legal policies and the content pages."""

import frappe
from frappe.tests.utils import FrappeTestCase

from abenext_website import help as help_center
from abenext_website import legal


class TestHelpCenter(FrappeTestCase):
	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		help_center.setup()
		cat = help_center.category("abenext-ai")
		cls.cat = cat
		for slug, title, published in (("zz-test-visible", "Zebra reconciliation guide", 1), ("zz-test-draft", "Zebra draft guide", 0)):
			route = f"help/abenext-ai/{slug}"
			if not frappe.db.exists("Help Article", {"route": route}):
				frappe.get_doc({
					"doctype": "Help Article", "title": title, "category": cat.name, "published": published,
					"content": "<h2>First</h2><p>zebrastripe text</p><h2>First</h2>", "route": route,
					"abx_section": "Troubleshooting", "abx_summary": "Test article", "author": "Administrator",
				}).insert(ignore_permissions=True)  # fmt: skip

	@classmethod
	def tearDownClass(cls):
		for r in frappe.get_all("Help Article", filters={"route": ["like", "help/abenext-ai/zz-test-%"]}, pluck="name"):
			frappe.delete_doc("Help Article", r, force=True)
		frappe.db.commit()
		super().tearDownClass()

	def test_categories_cover_every_product_and_shared_docs(self):
		slugs = {c.slug for c in help_center.categories()}
		self.assertTrue({"abenext-ai", "connect", "engage", "crm", "studio", "general"} <= slugs)

	def test_search_finds_published_only(self):
		titles = [r.title for r in help_center.search("zebrastripe")]
		self.assertIn("Zebra reconciliation guide", titles)
		self.assertNotIn("Zebra draft guide", titles)
		self.assertEqual(help_center.search("a"), [])

	def test_grouped_uses_sections(self):
		groups = help_center.grouped(self.cat.name)
		self.assertIn("troubleshooting", [g.key for g in groups])

	def test_toc_ids_are_unique(self):
		html, toc = help_center.with_toc("<h2>Set up</h2><h2>Set up</h2><h2 id='x'>Own</h2>")
		self.assertEqual([t[0] for t in toc], ["set-up", "set-up-2", "x"])
		self.assertIn('id="set-up-2"', html)

	def test_draft_article_is_not_served(self):
		self.assertIsNone(help_center.article("help/abenext-ai/zz-test-draft"))
		self.assertIsNotNone(help_center.article("help/abenext-ai/zz-test-visible"))


class TestHelpSync(FrappeTestCase):
	def tearDown(self):
		frappe.db.rollback()

	def test_sync_is_idempotent(self):
		help_center.sync_content(commit=False)
		report = help_center.sync_content(commit=False)
		self.assertEqual(report["created"] + report["updated"], 0)

	def test_desk_edit_is_kept(self):
		help_center.sync_content(commit=False)
		name = frappe.db.get_value("Help Article", {"route": "help/abenext-ai/faq"})
		doc = frappe.get_doc("Help Article", name)
		doc.content = "<p>Edited in Desk.</p>"
		doc.save()
		self.assertEqual(doc.abx_source, "")
		help_center.sync_content(commit=False)
		self.assertEqual(frappe.db.get_value("Help Article", name, "content"), "<p>Edited in Desk.</p>")

	def test_every_article_file_is_valid(self):
		for category, slug, path in help_center.content_files():
			meta, body = help_center._parse(path)
			self.assertTrue(body.strip(), path)
			for route in meta.get("related") or []:
				self.assertTrue(route.startswith("help/"), path)


class TestLegal(FrappeTestCase):
	def setUp(self):
		legal.sync_content(commit=False)

	def tearDown(self):
		frappe.db.rollback()
		legal.clear_cache()

	def test_drafts_are_not_public(self):
		self.assertFalse(legal.published())
		self.assertIsNone(legal.get("terms"))
		self.assertIsNotNone(legal.get("terms", preview=True))

	def test_gaps_block_publishing(self):
		doc = frappe.get_doc("Abenext Legal Policy", "terms")
		doc.status, doc.effective_date = "Published", frappe.utils.today()
		self.assertRaises(frappe.ValidationError, doc.save)

	def test_publish_then_wording_change_needs_new_revision(self):
		doc = frappe.get_doc("Abenext Legal Policy", "cookies")  # has no gaps
		doc.status, doc.effective_date = "Published", frappe.utils.today()
		doc.save()
		legal.clear_cache()
		self.assertEqual([p.slug for p in legal.published()], ["cookies"])
		doc.reload()
		doc.content += "<p>More.</p>"
		self.assertRaises(frappe.ValidationError, doc.save)
		doc.reload()
		doc.content += "<p>More.</p>"
		doc.revision = "1.1"
		doc.save()

	def test_published_policy_is_asked_at_checkout(self):
		from abenext_server.customer_portal import portal

		doc = frappe.get_doc("Abenext Legal Policy", "acceptable-use")  # no open gaps
		doc.status, doc.effective_date = "Published", frappe.utils.today()
		doc.save()
		legal.clear_cache()
		added = legal.link_portal_policies(commit=False)
		self.assertIn("Acceptable Use Policy 1.0", added)
		frappe.clear_document_cache("Abenext Portal Settings", "Abenext Portal Settings")
		self.assertIn("/legal/acceptable-use", [p["url"] for p in portal.required_policies("Checkout")])
		self.assertNotIn("/legal/acceptable-use", [p["url"] for p in portal.required_policies("Registration")])

	def test_desk_edit_is_kept_by_sync(self):
		doc = frappe.get_doc("Abenext Legal Policy", "acceptable-use")
		doc.content = "<p>Edited in Desk.</p>"
		doc.save()
		self.assertEqual(doc.source, "")
		self.assertIn("kept", legal.sync_content(commit=False)["acceptable-use"])
		self.assertEqual(frappe.db.get_value("Abenext Legal Policy", "acceptable-use", "content"), "<p>Edited in Desk.</p>")


class TestPages(FrappeTestCase):
	def test_content_pages_render(self):
		"""Needs the dev web server on port 8000, like the server app's PDF test."""
		import requests

		for path, code in (("/products/abenext-ai", 200), ("/products/nope", 404), ("/services/support", 200), ("/industries/pharma", 200),
				("/help", 200), ("/help?q=bank", 200), ("/help/general", 200), ("/status", 200), ("/downloads", 200), ("/legal", 200),
				("/legal/terms", 404), ("/kb", 301), ("/solutions", 200), ("/solutions/finance-automation", 200),
				("/solutions/nope", 404), ("/services/frappe-development", 200), ("/products/connect", 200), ("/home", 200),
				("/resources", 200), ("/releases", 200), ("/release-notes", 301), ("/sitemap.xml", 200), ("/robots.txt", 200)):  # fmt: skip
			r = requests.get("http://127.0.0.1:8000" + path, headers={"Host": frappe.local.site}, allow_redirects=False, timeout=60)
			self.assertEqual(r.status_code, code, path)
