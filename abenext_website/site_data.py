"""Structured content for the website's product, service and industry pages and its navigation.

Rules for this file:
- Only describe what exists. Product availability comes from Abenext Product (Release Status) in Desk; a
  capability marked "planned" is never shown as available.
- Abenext AI facts come from the abenext_ai app (README, code and change log), version noted in AI_VERSION.
- Clients are described generically, except The Threads Co and Design 360 Tshirts. Never name suppliers.
"""

import frappe

from abenext_website import legal
from abenext_website.site_content import PRODUCT_PAGES, SERVICE_PAGES, SOLUTIONS
from abenext_website.service_details import SERVICE_DETAILS

AI_VERSION = "1.4.4"

PRODUCTS = [
	{
		"slug": "abenext-ai",
		"product": "abenext_ai",
		"name": "Abenext AI",
		"icon": "sparkles",
		"tagline": "AI-assisted bank reconciliation, audit checks and payment reminders inside ERPNext.",
		"intro": "An open-source app for ERPNext. It reads your bank statements, matches every line, checks your books every night and reminds customers about overdue invoices. Your team approves every action; nothing posts to the books without a person's click.",
		"open_source": True,
		"sections": [
			{
				"title": "Bank Reconciliation",
				"icon": "landmark",
				"text": "Upload a text-based PDF bank statement. Abenext AI reads every line, checks every running balance and creates the Bank Transactions.",
				"points": [
					"Opening balance plus credits minus debits must equal the bank's running balance, line by line",
					"Bank layouts are settings (AI Bank Format), not code",
					"Rule matching by reference, amount, date and party, including several entries that add up to one line",
					"AI suggestions for lines the rules can't match, checked on the server and always waiting for approval",
					"Draft Journal Entries for bank charges and similar lines",
					"Reconciliation through ERPNext's own reconciliation, so the standard reports agree",
				],
			},
			{
				"title": "Audit Watchdog",
				"icon": "shield-check",
				"text": "13 built-in checks run every night across your accounts and stock, with a dashboard and a morning report by email.",
				"points": [
					"Duplicate supplier invoices, sales invoices, payments and stock entries",
					"Negative stock and negative cash balance",
					"Unusual journal entries, valuation jumps and selling below cost",
					"Back-dated entries, old uncleared bank entries, the same bank account on two parties and credit limits",
					"Explain with AI: a plain-language reason and a suggested fix (subscription)",
				],
			},
			{
				"title": "Collections Agent",
				"icon": "wallet",
				"text": "Polite, well-timed payment reminders for overdue invoices, sent on a schedule you set.",
				"points": [
					"Reminder stages by days overdue",
					"AI-written wording that stays courteous (subscription)",
					"Test mode to review every message before customers see it",
					"A log of every reminder sent",
				],
			},
		],
		"free": [
			"Statement reading with balance check",
			"Bank Transactions, rule matching, review and reconciliation",
			"Audit Watchdog checks",
		],
		"paid": [
			"AI suggestions for lines the rules can't match",
			"AI summaries and explanations",
			"AI-written collection reminders",
		],
		"requirements": [
			"Frappe and ERPNext version 15",
			"Python package pdfplumber in the bench environment",
			"Outbound HTTPS (port 443) from your server to abenext.com",
			"An outgoing Email Account for manager emails (notifications work without it)",
		],
		"install": "bench get-app https://github.com/Abenext/abenext_ai.git\nbench --site <your-site> install-app abenext_ai",
		"repo": "https://github.com/Abenext/abenext_ai",
	},
	{
		"slug": "connect",
		"product": "abenext_connect",
		"name": "Abenext Connect",
		"icon": "layers",
		"tagline": "Accounting systems, documents and client communication connected to ERPNext.",
		"intro": "Abenext Connect brings QuickBooks, accounting documents, file storage and client channels into one workspace in ERPNext, with your team reviewing before anything is posted.",
	},
	{
		"slug": "engage",
		"product": "abenext_engage",
		"name": "Abenext Engage",
		"icon": "headset",
		"tagline": "AI voice agents and customer follow-ups, recorded in ERPNext.",
		"intro": "Abenext Engage handles incoming and outgoing AI calls under call policies you set, and records reviews, commitments and follow-ups in ERPNext.",
	},
	{
		"slug": "crm",
		"product": "abenext_crm",
		"name": "Abenext CRM",
		"icon": "users",
		"tagline": "Organizations, contacts, leads and a sales pipeline on Frappe.",
		"intro": "Abenext CRM gives your sales team organizations, contacts, leads and opportunities in one pipeline.",
	},
	{
		"slug": "studio",
		"product": "abenext_studio",
		"name": "Abenext Studio",
		"icon": "pencil-ruler",
		"tagline": "Your company website, built and published from inside ERPNext.",
		"intro": "Abenext Studio builds your website from templates and components, then publishes it with one click and rolls back just as easily.",
	},
]

SERVICES = [
	{
		"slug": "erpnext-implementation",
		"anchor": "erpnext-implementation",
		"name": "ERPNext implementation",
		"icon": "layers",
		"tagline": "Plan, configure and launch ERPNext across your business.",
		"intro": "We map how your business runs, set ERPNext up around it and train your team, so you go live with confidence.",
		"points": [
			"Workshops and a clear plan",
			"Accounts, opening balances and data moved in",
			"Roles, approvals and permissions",
			"Training and go-live support through the first closing cycle",
		],
		"interest": "erpnext-implementation",
	},
	{
		"slug": "erpnext-customization",
		"anchor": "erpnext-customization",
		"name": "ERPNext customization",
		"icon": "settings-2",
		"tagline": "Forms, reports, workflows and apps shaped to how you work.",
		"intro": "Forms, reports, print formats, workflows and apps built on Frappe, fitted to how your team works. We keep ERPNext standard where it doesn't need to change, so upgrades stay simple.",
		"points": [
			"Custom forms and fields",
			"Reports and print formats",
			"Workflows and approvals",
			"Custom Frappe apps for processes ERPNext doesn't cover",
		],
		"interest": "erpnext-customization",
	},
	{
		"slug": "frappe-development",
		"anchor": "frappe-development",
		"name": "Frappe development",
		"icon": "code",
		"tagline": "Custom apps on the Frappe framework, built and maintained by the same team.",
		"intro": "When a process needs its own application, we build it on Frappe: its own documents, workflows, reports and portal pages, installed alongside ERPNext or on its own.",
		"points": ["Custom Frappe apps with their own documents and workflows", "Portal and website pages for your customers", "Reports, dashboards and print formats", "Versioned code, tests and documented deployment"],
		"interest": "frappe-development",
	},
	{
		"slug": "erpnext-data-migration",
		"anchor": "erpnext-data-migration",
		"name": "ERPNext data migration",
		"icon": "database",
		"tagline": "Your masters, balances and history moved into ERPNext, checked and reconciled.",
		"intro": "We move customers, suppliers, items, opening balances and open documents from your current system or an older ERPNext version, and reconcile the totals before you go live.",
		"points": ["Masters: customers, suppliers, items and accounts", "Opening balances and open documents", "Upgrades between ERPNext versions", "Totals reconciled with your current system before go-live"],
		"interest": "erpnext-data-migration",
	},
	{
		"slug": "erpnext-integrations",
		"anchor": "erpnext-integrations",
		"name": "ERPNext integrations and API",
		"icon": "plug",
		"tagline": "ERPNext connected to tax systems, websites and the tools you already use.",
		"intro": "We connect ERPNext with government systems, websites, order channels and other software through APIs, with logs and retries so nothing goes missing quietly.",
		"points": ["REST API integrations in both directions", "Government and tax system APIs", "Website and order channels", "Logs, retries and alerts for failed transfers"],
		"interest": "erpnext-integrations",
	},
	{
		"slug": "fbr-e-invoicing",
		"anchor": "fbr-e-invoicing",
		"name": "FBR e-invoicing",
		"icon": "receipt-text",
		"tagline": "Sales invoices sent to FBR straight from ERPNext.",
		"intro": "Sales invoices sent to FBR from ERPNext, with the FBR invoice number saved back on each invoice.",
		"points": [
			"Sales invoices sent to FBR from ERPNext",
			"FBR invoice number saved back on each invoice",
			"Live with clients in Pakistan",
		],
		"interest": "fbr-e-invoicing",
	},
	{
		"slug": "cloud-hosting",
		"anchor": "cloud-hosting",
		"name": "Cloud hosting for ERPNext",
		"icon": "cloud",
		"tagline": "Managed servers with backups and monitoring.",
		"intro": "Managed servers with SSL, regular backups, monitoring and updates handled for you.",
		"points": ["SSL certificates", "Regular backups", "Monitoring", "Updates handled for you"],
		"interest": "cloud-hosting",
	},
	{
		"slug": "support",
		"anchor": "support",
		"name": "Support and maintenance",
		"icon": "headset",
		"tagline": "Upgrades, fixes and a team that knows your system.",
		"intro": "Fixes, upgrades and new requests handled by people who know your system.",
		"points": ["Fixes", "Upgrades", "New requests and small changes"],
		"interest": "support",
	},
]

INDUSTRIES = [
	{"slug": "manufacturing", "name": "Manufacturing and textiles", "icon": "factory", "image": "industries/manufacturing.webp",
		"text": "Production planning, BOMs, job costing and stock across every stage.",
		"projects": ["threads-co", "aluminium", "home-textiles", "tannery"]},
	{"slug": "food", "name": "Food and FMCG", "icon": "utensils", "image": "industries/food.webp",
		"text": "Batches, expiry dates, distribution and daily sales registers.", "projects": ["water-delivery"]},
	{"slug": "poultry", "name": "Poultry and agriculture", "icon": "wheat", "image": "industries/poultry.webp",
		"text": "Flocks, daily production, feed consumption and farm-level costing.", "projects": ["poultry"]},
	{"slug": "pharma", "name": "Pharmaceuticals", "icon": "pill", "image": "industries/pharma.webp",
		"text": "Batch tracking, field force orders and controlled distribution.", "projects": ["pharma"]},
	{"slug": "healthcare", "name": "Healthcare and hospitals", "icon": "hospital", "image": "industries/healthcare.webp",
		"text": "Patients, appointments, procedures, billing and financial reporting.", "projects": ["hospital"]},
	{"slug": "real-estate", "name": "Real estate and property", "icon": "building-2", "image": "industries/real-estate.webp",
		"text": "Bookings, instalments, transfers and maintenance billing.", "projects": ["construction"]},
]  # fmt: skip

LEGAL = [
	("terms", "Terms and Conditions"),
	("privacy", "Privacy Policy"),
	("refunds", "Refund and Cancellation Policy"),
	("cookies", "Cookie Policy"),
	("licensing", "Software Licensing Terms"),
	("acceptable-use", "Acceptable Use Policy"),
	("data-processing", "Data Processing"),
	("open-source", "Open Source Licences"),
	("support-policy", "Support Policy"),
]

RESOURCES = [
	("/help", "book-open", "Help Center", "Guides, references and answers for every application."),
	("/downloads", "download", "Downloads", "Install the applications and see what's required."),
	("/releases", "file-text", "Release notes", "What changed in each version."),
	("/status", "activity", "System status", "Current status of Abenext services."),
	("/support", "headset", "Support", "How to get help, and what to include."),
	("/security", "lock", "Security", "How we protect licences, data and access."),
]


def product_status():
	"""product id -> (release status, summary, highlights) from Desk, or empty when the server app is absent."""
	out = {}
	if not frappe.db.exists("DocType", "Abenext Product"):
		return out
	for p in frappe.get_all(
		"Abenext Product",
		filters={"enabled": 1},
		fields=["name", "release_status", "summary", "highlights"],
	):
		out[p.name] = p
	return out


def products():
	"""Products with their live availability and Desk-maintained summary and highlights."""
	status = product_status()
	rows = []
	for p in PRODUCTS:
		s = status.get(p["product"])
		row = dict(p)
		row["available"] = bool(s and s.release_status == "Available")
		row["listed"] = bool(s)
		row["summary"] = (s.summary if s else "") or p["tagline"]
		row["highlights"] = [h.strip() for h in ((s.highlights if s else "") or "").splitlines() if h.strip()]
		row["url"] = f"/products/{p['slug']}"
		row["status_label"] = "Available" if row["available"] else "In development"
		row.update({k: v for k, v in PRODUCT_PAGES.get(p["slug"], {}).items() if k not in row})
		rows.append(row)
	return rows


def product(slug):
	return next((p for p in products() if p["slug"] == slug), None)


def service(slug):
	s = next((s for s in SERVICES if s["slug"] == slug), None)
	if not s:
		return None
	page, more = SERVICE_PAGES.get(slug, {}), SERVICE_DETAILS.get(slug, {})
	return {
		**more, **s, **{k: v for k, v in page.items() if k not in s},
		"display_name": page.get("display_name") or s["name"],
		"faq": (page.get("faq") or []) + (more.get("faq") or []),
	}  # fmt: skip


def services_grouped():
	groups = {"build": [], "run": []}
	for s in SERVICES:
		groups[SERVICE_PAGES.get(s["slug"], {}).get("group", "run")].append(s)
	return groups


def solutions():
	"""Every solution with its services, products and industries in full, for the page that shows them all in place."""
	by_slug = {p["slug"]: p for p in products()}
	return [
		{**s, "url": f"/solutions/{s['slug']}", "page_title": f"{s['name']} for ERPNext | Abenext",
			"services": [v for v in map(service, s["services"]) if v],
			"products": [by_slug[p] for p in s["products"] if p in by_slug],
			"industries": links("industry", s["industries"])}
		for s in SOLUTIONS
	]  # fmt: skip


def solution(slug):
	return next((s for s in SOLUTIONS if s["slug"] == slug), None)


def industry(slug):
	return next((i for i in INDUSTRIES if i["slug"] == slug), None)


def nav():
	"""Navigation shared by the header and footer, so every link goes to a real page."""
	return frappe._dict(
		products=[
			{"url": p["url"], "icon": p["icon"], "name": p["name"], "text": p["tagline"], "available": p["available"], "status": p["status_label"]}
			for p in products()
		],
		service_groups=[
			(label, [{"url": f"/services/{s['slug']}", "icon": s["icon"], "name": s["name"], "text": s["tagline"]} for s in services_grouped()[key]])
			for key, label in (("build", "Build"), ("run", "Run and connect"))
		],
		solutions=[{"url": f"/solutions/{s['slug']}", "icon": s["icon"], "name": s["name"], "text": s["tagline"]} for s in SOLUTIONS],
		services=[{"url": f"/services/{s['slug']}", "icon": s["icon"], "name": s["name"], "text": s["tagline"]} for s in SERVICES],
		industries=[{"url": f"/industries/{i['slug']}", "icon": i["icon"], "name": i["name"], "text": i["text"]} for i in INDUSTRIES],
		resources=[{"url": u, "icon": ic, "name": n, "text": t} for u, ic, n, t in RESOURCES],
		legal=[{"url": p.url, "name": p.title} for p in legal.published()],
	)


def links(kind, slugs):
	"""Link items ({url, icon, name, text}) for related products, services, solutions or industries, in the order given."""
	from abenext_website.site_content import SOLUTIONS

	source = {
		"product": (PRODUCTS, "/products/{}", "tagline"),
		"service": (SERVICES, "/services/{}", "tagline"),
		"solution": (SOLUTIONS, "/solutions/{}", "tagline"),
		"industry": (INDUSTRIES, "/industries/{}", "text"),
	}[kind]
	by_slug = {x["slug"]: x for x in source[0]}
	return [
		{"url": source[1].format(s), "icon": by_slug[s]["icon"], "name": by_slug[s].get("display_name") or by_slug[s]["name"], "text": by_slug[s].get(source[2])}
		for s in slugs
		if s in by_slug
	]
