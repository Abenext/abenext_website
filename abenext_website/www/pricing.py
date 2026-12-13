"""Public pricing: products, plans and prices from Abenext Product and Product Plan in Desk (abenext_server)."""

import frappe

from abenext_website.portal_pages import money
from abenext_website.website import base_context

no_cache = 1

ORDER = ["abenext_ai", "abenext_connect", "abenext_engage", "abenext_crm", "abenext_studio"]
ICONS = {"abenext_ai": "sparkles", "abenext_connect": "layers", "abenext_engage": "headset", "abenext_crm": "users", "abenext_studio": "pencil-ruler"}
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
		description="Prices for Abenext AI, Connect, Engage, CRM and Studio. Abenext AI's app is free and open source; AI features and the other applications are licensed per site.",
	)
	catalogue = {p["product"]: p for p in portal.public_catalogue()}
	products = []
	for pid in ORDER:
		p = catalogue.get(pid)
		if not p:
			continue
		plans = p["plans"] if p["available"] else []
		first = dict(plans[0], usage_labels=usage_labels(plans[0])) if plans else None
		plans = sorted(
			(dict(pl, usage_labels=usage_labels(pl)) for pl in plans),
			key=lambda pl: (
				pl["prices"].get("PKR", {}).get("month") or pl["prices"].get("USD", {}).get("month") or 0,
				pl.get("ai_lines") or 0,
				_tool_rank(pl.get("ai_tools")),
			),
		)
		first = dict(plans[0]) if plans else None
		products.append(dict(p, icon=ICONS[pid], plans=plans, first=first))
	context.products = products
	context.money = money
	customer = portal.customer_for_user()
	context.currency = (
		frappe.db.get_value("Customer", customer, "default_currency") if customer else None
	) or "PKR"
	rows = [("One site per licence", {p["product"]: ("Yes" if p["released"] else "At release") for p in products})]
	if any(p.get("open_source_url") for p in products):
		rows.append(("Free open-source app", {p["product"]: ("Yes (MIT)" if p.get("open_source_url") else "—") for p in products}))
	if any(p.get("ai") for p in products):
		rows.append(("AI lines a month", {p["product"]: (_range([pl.get("ai_lines") for pl in p["plans"]]) if p["available"] and p.get("ai") else "—") for p in products}))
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


AI_TOOL_ORDER = ["Bank Reconciliation", "Audit Watchdog", "Collections Agent"]


def _tool_rank(tools):
	"""Plans at the same price follow the tools' order in the app."""
	ranks = [AI_TOOL_ORDER.index(t) for t in (tools or []) if t in AI_TOOL_ORDER]
	return min(ranks) if ranks else len(AI_TOOL_ORDER)


def _range(values):
	values = sorted(v for v in values if v)
	if not values:
		return "—"
	return f"{values[0]:,}" if values[0] == values[-1] else f"{values[0]:,} to {values[-1]:,}"


def usage_labels(plan):
	labels = []
	if plan.get("ai_lines"):
		labels.append(f"{plan['ai_lines']:,} AI lines a month")
	labels += plan.get("ai_tools") or []
	for meter, label, div in METERS:
		qty = plan.get("included_usage", {}).get(meter)
		if qty:
			labels.append(f"{qty // div:,} {label.replace(' a month', '').lower()} a month")
	return labels
