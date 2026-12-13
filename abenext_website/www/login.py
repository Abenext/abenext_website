"""Abenext-branded sign-in, sign-up and password reset.

Frappe's own login page logic runs first (redirects for signed-in users, sign-up and email-link settings,
social logins, LDAP); only the design changes. The form posts to Frappe's standard endpoints, so passwords,
two-factor authentication, rate limits and Desk logins behave exactly as before.
"""

import frappe
from frappe.www import login as frappe_login

from abenext_website.website import base_context

no_cache = 1


def get_context(context):
	if (
		frappe.session.user != "Guest"
		and not frappe.form_dict.get("redirect-to")
		and frappe.session.data.user_type == "Website User"
		and "abenext_server" in frappe.get_installed_apps()
	):
		frappe.local.flags.redirect_location = "/portal"
		raise frappe.Redirect
	frappe_login.get_context(context)  # raises a redirect when already signed in
	base_context(
		context,
		"/login",
		title="Sign in | Abenext",
		description="Sign in to your Abenext account to manage licences, subscriptions and invoices.",
	)
	context.abx_body_class = "abx-auth-body"
	context.portal_home = "/portal" if "abenext_server" in frappe.get_installed_apps() else "/me"
	context.metatags = {"robots": "noindex"}
	# Use the site administrator’s Website Settings > Head HTML for login styling.
	context.abx_custom_head_html = frappe.db.get_single_value("Website Settings", "head_html") or ""
	return context
