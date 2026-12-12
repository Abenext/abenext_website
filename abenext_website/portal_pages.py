"""Shared setup for the customer portal pages (/portal). The data and every rule live in abenext_server."""

from urllib.parse import quote

import frappe

from abenext_website.website import base_context


def setup(context, path, title):
	"""Sign-in check, brand context and CSRF token. Returns the abenext_server portal module."""
	if "abenext_server" not in frappe.get_installed_apps():
		raise frappe.PageDoesNotExistError
	if frappe.session.user == "Guest":
		frappe.local.flags.redirect_location = "/login?redirect-to=" + quote(frappe.request.full_path.rstrip("?") if frappe.request else path)
		raise frappe.Redirect
	from abenext_server.customer_portal import portal

	base_context(context, path, title=title, description="Your Abenext account: licences, subscriptions and invoices.")
	context.no_cache = 1
	context.abx_body_class = "abx-portal-body"
	context.csrf_token = frappe.sessions.get_csrf_token()
	context.user_email = frappe.session.user
	return portal


def money(amount, currency):
	"""PKR 9,000 / USD 35.00: whole rupees, cents for dollars."""
	amount = float(amount or 0)
	if currency == "PKR":
		return f"PKR {amount:,.0f}"
	return f"{currency} {amount:,.2f}"
