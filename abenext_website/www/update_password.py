"""Set or change a password, in the style of the sign-in page.

People come here from the welcome and password reset emails (?key=…), from Frappe when a password has expired, or
from their account to change it. Only the page is ours: Frappe's update_password checks the link, the current
password and the password rules, signs the person in and says where to go next."""

import frappe

from abenext_website.website import base_context

no_cache = 1


def get_context(context):
	base_context(context, "/update-password", title="Set your password | Abenext", description="Choose the password for your Abenext account.")
	context.abx_body_class = "abx-auth-body"
	context.metatags = {"robots": "noindex"}
	signed_in = frappe.session.user != "Guest"
	context.has_key = bool(frappe.form_dict.get("key"))
	context.expired = bool(frappe.form_dict.get("password_expired"))
	# Without a link, only someone who is signed in can change a password, and only with the current one.
	context.usable = context.has_key or signed_in
	context.csrf_token = frappe.sessions.get_csrf_token() if signed_in else ""
	context.portal_home = "/portal" if "abenext_server" in frappe.get_installed_apps() else "/me"
	return context
