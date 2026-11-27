# Copyright (c) 2026, Abenext and contributors
# For license information, please see license.txt

import re

import frappe
from frappe.model.document import Document


def clean_slug(value):
	return re.sub(r"[^a-z0-9-]+", "-", (value or "").strip().lower()).strip("-")


class WebsiteProject(Document):
	def autoname(self):
		self.slug = clean_slug(self.slug or self.tab_label)
		if not self.slug:
			frappe.throw("Please enter a web address for this project.")
		self.name = self.slug

	def validate(self):
		if self.slug != self.name:
			# the web address is the record's name; keep them in step
			self.slug = self.name

	def on_update(self):
		frappe.website.utils.clear_cache()

	def on_trash(self):
		frappe.website.utils.clear_cache()
