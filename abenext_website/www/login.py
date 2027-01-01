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
	_social_logins(context)
	context.metatags = {"robots": "noindex"}
	# Use the site administrator’s Website Settings > Head HTML for login styling.
	context.abx_custom_head_html = frappe.db.get_single_value("Website Settings", "head_html") or ""
	return context


GOOGLE_G = (
	'<svg class="abx-auth__g" viewBox="0 0 48 48" width="18" height="18" aria-hidden="true">'
	'<path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9.1 3.6l6.8-6.8C35.8 2.4 30.3 0 24 0 14.6 0 6.6 5.4 2.6 13.3l7.9 6.1C12.4 13.7 17.7 9.5 24 9.5z"/>'
	'<path fill="#4285F4" d="M46.1 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.4c-.5 2.9-2.2 5.3-4.6 7l7.4 5.7c4.3-4 6.9-9.9 6.9-17.2z"/>'
	'<path fill="#FBBC05" d="M10.5 28.6c-.5-1.4-.8-3-.8-4.6s.3-3.2.8-4.6l-7.9-6.1C1 16.6 0 20.2 0 24s1 7.4 2.6 10.7l7.9-6.1z"/>'
	'<path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.4-5.7c-2.1 1.4-4.8 2.3-8.5 2.3-6.3 0-11.6-4.2-13.5-10l-7.9 6.1C6.6 42.6 14.6 48 24 48z"/></svg>'
)


def social_buttons(redirect_to: str) -> list[dict]:
	"""Enabled sign-in providers (Social Login Key in Desk) with links that come back to `redirect_to`."""
	from frappe.utils.oauth import get_oauth2_authorize_url

	out = []
	for p in frappe.get_all(
		"Social Login Key",
		filters={"enable_social_login": 1},
		fields=["name", "provider_name", "client_id", "base_url"],
		order_by="name",
	):
		if not (p.client_id and p.base_url):
			continue
		out.append(
			{
				"name": p.name,
				"provider_name": p.provider_name,
				"auth_url": get_oauth2_authorize_url(p.name, redirect_to),
				"icon": GOOGLE_G if p.name.lower() == "google" else "",
			}
		)
	return out


def _social_logins(context):
	"""Sign in or sign up with Google and other providers set up in Desk (Social Login Key).

	Without a "redirect-to", Frappe would send a new website user to /me; send them to the portal instead.
	Google gets its own mark, and the buttons are labelled for the panel they sit in."""
	from frappe.utils.oauth import get_oauth2_authorize_url

	wanted = frappe.local.request.args.get("redirect-to") if getattr(frappe.local, "request", None) else None
	for p in context.get("provider_logins") or []:
		if not wanted and p.get("name"):
			p["auth_url"] = get_oauth2_authorize_url(p["name"], context.portal_home)
		if (p.get("name") or "").lower() == "google":
			p["icon"] = GOOGLE_G
