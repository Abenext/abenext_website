import frappe

from abenext_website.website import base_context

no_cache = 1
ORDER = ["Operational", "Maintenance", "Degraded performance", "Partial outage", "Major outage"]


def get_context(context):
	base_context(context, "/status", title="System status | Abenext", description="Current status of Abenext services and recent incidents.")
	services, incidents = [], []
	if frappe.db.table_exists("Abenext Service Status"):
		services = frappe.get_all("Abenext Service Status", filters={"show_on_website": 1},
			fields=["service_name", "status", "description", "modified"], order_by="sort_order asc, service_name asc")  # fmt: skip
		incidents = frappe.get_all("Abenext Incident", filters={"published": 1},
			fields=["name", "title", "status", "services", "started_at", "resolved_at", "updates", "modified"],
			order_by="started_at desc", limit=15)  # fmt: skip
	fmt = lambda d, f="d MMM yyyy, HH:mm": frappe.utils.format_datetime(d, f) if d else ""  # noqa: E731
	for i in incidents:
		i.started_label, i.resolved_label = fmt(i.started_at), fmt(i.resolved_at, "d MMM, HH:mm")
	context.services = services
	context.open_incidents = [i for i in incidents if i.status != "Resolved"]
	context.past_incidents = [i for i in incidents if i.status == "Resolved"]
	worst = max((ORDER.index(s.status) for s in services if s.status in ORDER), default=0)
	context.overall = ORDER[worst] if services else None
	context.updated = fmt(max((s.modified for s in services), default=None))
	return context
