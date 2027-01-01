"""Three-step checkout over the existing portal: account, company and site, then trial or subscription."""

from urllib.parse import urlencode

import frappe

from abenext_website.portal_pages import money
from abenext_website.site_data import PRODUCTS
from abenext_website.website import base_context

no_cache = 1


def get_context(context):
	if "abenext_server" not in frappe.get_installed_apps():
		raise frappe.PageDoesNotExistError
	from abenext_server.customer_portal import portal

	base_context(context, "/checkout", title="Checkout | Abenext", description="Start a trial or subscribe to an Abenext application.")
	context.metatags = {"robots": "noindex"}
	args = frappe.form_dict
	plan_id = (args.get("plan") or "").strip()
	period = args.get("period") if args.get("period") in ("month", "year") else "month"
	plan = frappe.db.get_value(
		"Abenext Product Plan", plan_id, ["name", "plan_name", "product", "enabled", "show_in_catalogue", "allow_trial"], as_dict=True
	) if plan_id else None
	product = frappe.db.get_value("Abenext Product", plan.product, ["product_name", "release_status"], as_dict=True) if plan else None
	context.ok = bool(plan and plan.enabled and plan.show_in_catalogue and product and product.release_status == "Available")
	if not context.ok:
		return context

	prices = {}
	for row in frappe.get_all("Abenext Plan Price", filters={"parent": plan.name, "parenttype": "Abenext Product Plan"}, fields=["billing_period", "currency", "price"]):
		prices.setdefault(row.currency, {})[row.billing_period] = row.price
	doc = frappe.get_cached_doc("Abenext Product Plan", plan.name)
	usage = []
	for u in doc.usage:
		if u.unlimited or not u.included:
			continue
		if u.meter == "telephony.seconds":
			usage.append(f"{u.included // 60:,} call minutes a month")
		elif u.meter == "messages.count":
			usage.append(f"{u.included:,} messages a month")
		elif u.meter == "ai.units":
			usage.append(f"{u.included:,} AI units a month")

	user = frappe.session.user
	context.is_guest = user == "Guest"
	context.is_staff = not context.is_guest and frappe.get_cached_value("User", user, "user_type") == "System User"
	customer = None if context.is_guest else portal.customer_for_user(user)
	currency = frappe.db.get_value("Customer", customer, "default_currency") if customer else None
	from abenext_server.customer_portal import ai_adapter

	is_ai = ai_adapter.is_ai_product(plan.product)
	# Abenext Studio for several websites: the licence belongs to a Studio account, not to one site (R104 in Studio).
	is_studio = plan.product == "abenext_studio"
	if is_studio:
		limit = frappe.utils.cint(doc.get("site_limit"))
		storage = frappe.utils.cint(doc.get("storage_mb"))
		usage = [("Unlimited websites" if not limit else ("1 website" if limit == 1 else f"{limit} websites"))]
		if storage:
			usage.append(f"{storage / 1024:g} GB storage per website")
	if is_ai:
		facts = ai_adapter.plan_facts(doc)
		usage = ([f"{facts['ai_lines']:,} AI lines a month"] if facts["ai_lines"] else []) + facts["ai_tools"]
		last = frappe.get_all("AI License", filters={"customer": customer}, fields=["name", "site_url"], order_by="creation desc", limit=1) if customer else []
		existing = {"name": last[0].name, "site_domain": last[0].site_url} if last else None
		ever_had = bool(last)
	else:
		existing = frappe.db.get_value(
			"Abenext Product Licence", {"customer": customer, "product": plan.product, "status": ["!=", "Revoked"]}, ["name", "site_domain"], as_dict=True
		) if customer else None
		ever_had = bool(customer and frappe.db.exists("Abenext Product Licence", {"customer": customer, "product": plan.product}))
	trial_days = frappe.utils.cint(portal.settings().trial_days)
	unpaid = frappe.db.get_value(
		"Sales Invoice",
		{"customer": customer, "docstatus": 1, "is_return": 0, "subscription": ["is", "set"], "outstanding_amount": [">", 0.005]},
		"name",
	) if customer else None

	context.update(
		{
			"plan": plan,
			"is_ai": is_ai,
			"is_studio": is_studio,
			"product_icon": next((p["icon"] for p in PRODUCTS if p["product"] == plan.product), "package"),
			"product": product,
			"period": period,
			"prices": prices,
			"periods": sorted({k for per in prices.values() for k in per}, key=["month", "year"].index),
			"usage": usage,
			"currency": currency,
			"customer": customer,
			"customer_name": frappe.db.get_value("Customer", customer, "customer_name") if customer else None,
			"site": (existing or {}).get("site_domain") or "",
			"trial_ok": bool(trial_days and plan.allow_trial and not ever_had),
			"trial_days": trial_days,
			"mode": "trial" if args.get("mode") == "trial" else "subscribe",
			"unpaid": unpaid,
			"terms": portal.terms_links(),
			"money": money,
			"request_id": frappe.generate_hash(length=24),
			"here": "/checkout?" + urlencode({"plan": plan.name, "period": period, "mode": args.get("mode") or "subscribe"}),
			"csrf_token": frappe.sessions.get_csrf_token() if not context.is_guest else "",
			"countries": frappe.get_all("Country", pluck="name", order_by="name") if (not context.is_guest and not customer) else [],
			"step": 1 if context.is_guest else 2,
		}
	)
	if context.is_guest:
		from abenext_website.www.login import social_buttons

		context.provider_logins = social_buttons(context.here)
	if context.trial_ok is False and context.mode == "trial":
		context.mode = "subscribe"
	return context
