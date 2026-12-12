"""Public pricing: products, plans and prices from Abenext Product and Product Plan in Desk (abenext_server)."""

import frappe

from abenext_website.portal_pages import money
from abenext_website.website import base_context

no_cache = 1

ORDER = ["abenext_connect", "abenext_engage", "abenext_crm", "abenext_studio"]
ICONS = {"abenext_connect": "layers", "abenext_engage": "headset", "abenext_crm": "users", "abenext_studio": "pencil-ruler"}
METERS = [
	("messages.count", "Messages a month", 1),
	("ai.units", "AI units a month", 1),
	("telephony.seconds", "Call minutes a month", 60),
]


def get_context(context):
	if "abenext_server" not in frappe.get_installed_apps():
		raise frappe.PageDoesNotExistError
	from abenext_server.customer_portal import portal

	base_context(
		context,
		"/pricing",
		title="Pricing | Abenext",
		description="Prices for Abenext Connect, Engage, CRM and Studio. One licence per application, per site.",
	)
	catalogue = {p["product"]: p for p in portal.public_catalogue()}
	products = []
	for pid in ORDER:
		p = catalogue.get(pid)
		if not p:
			continue
		plans = p["plans"] if p["available"] else []
		first = dict(plans[0], usage_labels=usage_labels(plans[0])) if plans else None
		products.append(dict(p, icon=ICONS[pid], plans=plans, first=first))
	context.products = products
	context.money = money
	customer = portal.customer_for_user()
	context.currency = (
		frappe.db.get_value("Customer", customer, "default_currency") if customer else None
	) or "PKR"
	rows = [("One site per licence", {p["product"]: ("Yes" if p["available"] else "At release") for p in products})]
	for meter, label, div in METERS:
		vals = {}
		for p in products:
			inc = (p["first"] or {}).get("included_usage", {}).get(meter) if p["first"] else None
			vals[p["product"]] = (f"{inc // div:,}" if inc else "—") if p["available"] else "—"
		if any(v not in ("—",) for v in vals.values()):
			rows.append((label, vals))
	context.compare_rows = rows
	context.terms = portal.terms_links()
	context.trial_days = frappe.utils.cint(portal.settings().trial_days)
	return context


def usage_labels(plan):
	labels = []
	for meter, label, div in METERS:
		qty = plan.get("included_usage", {}).get(meter)
		if qty:
			labels.append(f"{qty // div:,} {label.replace(' a month', '').lower()} a month")
	return labels
