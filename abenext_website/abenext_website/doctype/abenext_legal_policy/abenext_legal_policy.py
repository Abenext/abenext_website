# Copyright (c) 2026, Abenext. All rights reserved.

import re

import frappe
from frappe import _
from frappe.model.document import Document

SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class AbenextLegalPolicy(Document):
	def validate(self):
		if not self.flags.from_repository and not self.is_new() and self.has_value_changed("content"):
			self.source = ""  # edited in Desk: the repository sync leaves it alone from now on
		self.slug = (self.slug or "").strip().lower()
		if not SLUG.match(self.slug):
			frappe.throw(_("Address may only use lower-case letters, numbers and single hyphens."))
		if self.status == "Published":
			if "abx-todo" in (self.content or ""):
				frappe.throw(_("This policy still has highlighted gaps for you to fill in. Replace them before publishing."))
			if not self.effective_date:
				frappe.throw(_("Set the effective date before publishing."))
			before = self.get_doc_before_save()
			if before and before.status == "Published" and before.content != self.content and before.revision == self.revision:
				frappe.throw(_("The wording changed. Give this version a new revision so acceptances stay accurate."))

	def on_change(self):
		from abenext_website import legal

		legal.clear_cache()
