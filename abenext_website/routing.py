"""Keeps customers out of Desk addresses.

After signing in or setting a password, Frappe sends people without another destination to the first app on its
apps screen. For a customer that is a Desk page they may not open, so they got "Not Permitted"."""

import frappe
from werkzeug.exceptions import abort
from werkzeug.utils import redirect


def customers_to_portal():
	request = frappe.local.request
	path = request.path
	if request.method != "GET" or not (path in ("/app", "/apps") or path.startswith("/app/")):
		return
	data = getattr(frappe.session, "data", None) or {}
	if frappe.session.user == "Guest" or data.get("user_type") != "Website User":
		return
	if "abenext_server" in frappe.get_installed_apps():
		abort(redirect("/portal"))


def abx_message_page(primary_action=None) -> dict:
	"""For www/message.html: the page's basics, and where a signed-in person should go instead of "Login".

	The template asks for this itself, because Frappe shows "Not Permitted" with our template but without
	message.py."""
	from abenext_website.website import asset_version

	out = frappe._dict(v=asset_version(), denied=(primary_action or "").startswith("/login"), user=None, go_to=None)
	if frappe.session.user != "Guest":
		out.user = frappe.session.user
		if out.denied:  # signing in again wouldn't help
			customer = (frappe.session.data or {}).get("user_type") == "Website User"
			portal = "/portal" if "abenext_server" in frappe.get_installed_apps() else "/me"
			out.go_to = (portal, "Go to your account") if customer else ("/app", "Go to Desk")
	return out
