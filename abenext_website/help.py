"""Help Center on Frappe's own Help Article and Help Category.

- One Help Category per product (route help/<slug>) plus "General" for shared topics.
- Custom fields on Help Article: section, summary, applicable version, last verified date, order, related
  articles and search keywords. "Published" decides what visitors see; unpublished articles are drafts.
- Articles are written in the repository (help_content/<category>/<slug>.html with a JSON header) next to their
  screenshots (public/help/...), and loaded with `sync_content`. Articles created in Desk are never touched by it.

    bench --site <site> execute abenext_website.help.setup
    bench --site <site> execute abenext_website.help.sync_content
"""

import hashlib
import json
import os
import re

import frappe
from frappe import _
from frappe.rate_limiter import rate_limit
from frappe.utils import cint, getdate

SECTIONS = [
	("overview", "Product overview"),
	("getting-started", "Getting started"),
	("installation", "Installation"),
	("configuration", "Configuration"),
	("user-guides", "User guides"),
	("administrator-guides", "Administrator guides"),
	("feature-reference", "Feature reference"),
	("integrations", "Integrations"),
	("reports", "Reports"),
	("troubleshooting", "Troubleshooting"),
	("faq", "Frequently asked questions"),
	("release-notes", "Release notes"),
]
SECTION_LABEL = dict(SECTIONS)
SECTION_BY_LABEL = {label: key for key, label in SECTIONS}

CATEGORIES = [
	# slug, name, product id (availability comes from Abenext Product), icon, description
	("abenext-ai", "Abenext AI", "abenext_ai", "sparkles", "Bank reconciliation, Audit Watchdog and Collections Agent in ERPNext."),
	("connect", "Abenext Connect", "abenext_connect", "layers", "QuickBooks, documents, files and client channels."),
	("engage", "Abenext Engage", "abenext_engage", "headset", "AI voice agents, call reviews and follow-ups."),
	("crm", "Abenext CRM", "abenext_crm", "users", "Organizations, contacts, leads and pipeline."),
	("studio", "Abenext Studio", "abenext_studio", "pencil-ruler", "Websites for your clients, built in Studio and hosted by Abenext."),
	("general", "Accounts, licences and billing", None, "book-open", "Installation, licensing, billing, the customer portal, security, updates and support."),
]  # fmt: skip

CONTENT_DIR = os.path.join(os.path.dirname(__file__), "help_content")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

CUSTOM_FIELDS = {
	"Help Article": [
		{"fieldname": "abx_section", "label": "Section", "fieldtype": "Select", "options": "\n".join(l for _k, l in SECTIONS), "insert_after": "category", "in_list_view": 1},
		{"fieldname": "abx_order", "label": "Order", "fieldtype": "Int", "insert_after": "abx_section", "description": "Lower numbers come first in the section"},
		{"fieldname": "abx_summary", "label": "Summary", "fieldtype": "Small Text", "insert_after": "abx_order", "description": "One or two sentences for lists and search results"},
		{"fieldname": "abx_app_version", "label": "Applies to version", "fieldtype": "Data", "insert_after": "abx_summary"},
		{"fieldname": "abx_verified_on", "label": "Last verified", "fieldtype": "Date", "insert_after": "abx_app_version"},
		{"fieldname": "abx_keywords", "label": "Search keywords", "fieldtype": "Small Text", "insert_after": "abx_verified_on"},
		{"fieldname": "abx_related", "label": "Related articles", "fieldtype": "Small Text", "insert_after": "abx_keywords", "description": "Routes of related articles, one per line, for example help/abenext-ai/install"},
		{"fieldname": "abx_source", "label": "Source", "fieldtype": "Data", "insert_after": "abx_related", "read_only": 1, "description": "Set when the article is loaded from the website repository"},
	],
	"Help Category": [
		{"fieldname": "abx_product", "label": "Product", "fieldtype": "Data", "insert_after": "category_name", "description": "Abenext Product id, for availability badges"},
		{"fieldname": "abx_icon", "label": "Icon", "fieldtype": "Data", "insert_after": "abx_product"},
		{"fieldname": "abx_order", "label": "Order", "fieldtype": "Int", "insert_after": "abx_icon"},
	],
}  # fmt: skip


# ---------------------------------------------------------------- set-up


def setup():
	"""Custom fields and the six categories. Safe to run again; never changes a category's text once set."""
	from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

	create_custom_fields(CUSTOM_FIELDS, update=True)
	for i, (slug, name, product, icon, desc) in enumerate(CATEGORIES, 1):
		route = f"help/{slug}"
		existing = frappe.db.get_value("Help Category", {"route": route})
		if existing:
			continue
		frappe.get_doc(
			{
				"doctype": "Help Category",
				"category_name": name,
				"category_description": desc,
				"published": 1,
				"route": route,
				"abx_product": product,
				"abx_icon": icon,
				"abx_order": i,
			}
		).insert(ignore_permissions=True)
	frappe.db.commit()
	return "Help Center ready"


def _parse(path):
	"""An article file: a JSON header, a line with ---, then the HTML body."""
	with open(path, encoding="utf-8") as f:
		text = f.read()
	head, sep, body = text.partition("\n---\n")
	if not sep:
		raise ValueError(f"{path}: missing the --- line after the JSON header")
	meta = json.loads(head)
	for key in ("title", "section", "summary"):
		if not meta.get(key):
			raise ValueError(f"{path}: '{key}' is required")
	if meta["section"] not in SECTION_LABEL:
		raise ValueError(f"{path}: unknown section {meta['section']}")
	return meta, body.strip()


def article_validate(doc, method=None):
	"""An article edited in Desk is the editor's from then on: the repository sync leaves it alone."""
	if doc.flags.from_repository or doc.is_new() or not doc.get("abx_source"):
		return
	if any(doc.has_value_changed(f) for f in ("content", "title", "abx_summary")):
		doc.abx_source = ""


def _digest(path, publish):
	with open(path, "rb") as f:
		return hashlib.sha1(f.read() + (b"1" if publish else b"0")).hexdigest()[:12]


def content_files():
	out = []
	if not os.path.isdir(CONTENT_DIR):
		return out
	for category in sorted(os.listdir(CONTENT_DIR)):
		folder = os.path.join(CONTENT_DIR, category)
		if not os.path.isdir(folder):
			continue
		for name in sorted(os.listdir(folder)):
			if name.endswith(".html"):
				out.append((category, name[:-5], os.path.join(folder, name)))
	return out


def sync_content(publish=True, commit=True):
	"""Load the repository's articles into Help Articles (create or update those it created before)."""
	categories = {r.route.split("/", 1)[1]: r.name for r in frappe.get_all("Help Category", fields=["name", "route"]) if (r.route or "").startswith("help/")}
	report = {"created": 0, "updated": 0, "unchanged": 0, "drafts": 0}
	for category, slug, path in content_files():
		if category not in categories:
			raise ValueError(f"{path}: no Help Category help/{category}; run help.setup first")
		if not SLUG.match(slug):
			raise ValueError(f"{path}: file names use lowercase words and hyphens")
		meta, body = _parse(path)
		route = f"help/{category}/{slug}"
		values = {
			"title": meta["title"],
			"category": categories[category],
			"published": 1 if (publish and not meta.get("draft")) else 0,
			"level": meta.get("level") or "Beginner",
			"content": body,
			"route": route,
			"author": meta.get("author") or "Abenext",
			"abx_section": SECTION_LABEL[meta["section"]],
			"abx_order": cint(meta.get("order")),
			"abx_summary": meta["summary"],
			"abx_app_version": meta.get("version") or "",
			"abx_verified_on": meta.get("verified") or None,
			"abx_keywords": "\n".join(meta.get("keywords") or []),
			"abx_related": "\n".join(meta.get("related") or []),
			"abx_source": f"help_content/{category}/{slug}.html#{_digest(path, publish)}",
		}
		if not values["published"]:
			report["drafts"] += 1
		name = frappe.db.get_value("Help Article", {"route": route})
		if name:
			doc = frappe.get_doc("Help Article", name)
			if not doc.get("abx_source"):
				continue  # written in Desk: never overwritten
			# Frappe normalises Text Editor HTML on save, so compare the source file's digest, not the content.
			changed = doc.abx_source != values["abx_source"] or doc.category != values["category"]
			if changed:
				doc.update(values)
				doc.flags.from_repository = True
				doc.save(ignore_permissions=True)
				report["updated"] += 1
			else:
				report["unchanged"] += 1
		else:
			new = frappe.get_doc({"doctype": "Help Article", **values})
			new.flags.from_repository = True
			new.insert(ignore_permissions=True)
			report["created"] += 1
	if commit:
		frappe.db.commit()
	clear_cache()
	return report


# ---------------------------------------------------------------- reading


def categories():
	"""Published categories with their article counts and availability."""
	from abenext_website.site_data import product_status

	status = product_status()
	rows = frappe.get_all(
		"Help Category",
		filters={"published": 1, "route": ["like", "help/%"]},
		fields=["name", "category_name", "category_description", "route", "abx_product", "abx_icon", "abx_order"],
		order_by="abx_order asc, category_name asc",
	)
	counts = {
		r.category: r.n
		for r in frappe.get_all(
			"Help Article", filters={"published": 1}, fields=["category", "count(name) as n"], group_by="category"
		)
	}
	out = []
	for r in rows:
		s = status.get(r.abx_product) if r.abx_product else None
		out.append(
			frappe._dict(
				name=r.name,
				title=r.category_name,
				text=r.category_description,
				slug=r.route.split("/", 1)[1],
				url="/" + r.route,
				icon=r.abx_icon or "book-open",
				articles=counts.get(r.name, 0),
				# Documentation exists for what's released: a category with published articles isn't "coming soon",
				# whatever the product's sales status (Abenext AI's open-source app is released before its plans are sold).
				available=bool(counts.get(r.name)) or ((s.release_status == "Available") if s else True),
				product=r.abx_product,
			)
		)
	return out


def category(slug):
	return next((c for c in categories() if c.slug == slug), None)


ARTICLE_FIELDS = ["name", "title", "route", "abx_section", "abx_order", "abx_summary", "abx_app_version", "abx_verified_on", "modified"]


def articles(category_name):
	rows = frappe.get_all(
		"Help Article",
		filters={"published": 1, "category": category_name},
		fields=ARTICLE_FIELDS,
		order_by="abx_order asc, title asc",
	)
	for r in rows:
		r.url = "/" + r.route
		r.section_key = SECTION_BY_LABEL.get(r.abx_section, "user-guides")
	return rows


def articles_by_slug(category_name, slugs):
	"""Published articles of a category with these route endings, in the order given (for product pages)."""
	by_slug = {r.route.rsplit("/", 1)[-1]: r for r in articles(category_name)}
	return [frappe._dict(r, description=r.abx_summary) for r in (by_slug.get(s) for s in slugs) if r]


def grouped(category_name):
	"""Articles of a category in the twelve sections, in order; empty sections left out."""
	rows = articles(category_name)
	out = []
	for key, label in SECTIONS:
		items = [r for r in rows if r.section_key == key]
		if items:
			out.append(frappe._dict(key=key, label=label, articles=items))
	return out


def article(route):
	name = frappe.db.get_value("Help Article", {"route": route, "published": 1})
	return frappe.get_doc("Help Article", name) if name else None


def related(doc):
	routes = [r.strip().strip("/") for r in (doc.get("abx_related") or "").splitlines() if r.strip()]
	if not routes:
		return []
	rows = frappe.get_all(
		"Help Article", filters={"published": 1, "route": ["in", routes]}, fields=["title", "route", "abx_summary"]
	)
	order = {r: i for i, r in enumerate(routes)}
	rows.sort(key=lambda r: order.get(r.route, 99))
	for r in rows:
		r.url = "/" + r.route
	return rows


HEADING = re.compile(r"<h2([^>]*)>(.*?)</h2>", re.S | re.I)


def with_toc(html):
	"""Give each <h2> an id (if it has none) and return (html, [(id, text)]) for the table of contents."""
	toc, used = [], set()

	def repl(m):
		attrs, inner = m.group(1), m.group(2)
		text = re.sub(r"<[^>]+>", "", inner).strip()
		ident = re.search(r"""id=["']([^"']+)["']""", attrs)
		if ident:
			hid = ident.group(1)
		else:
			hid = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "section"
			base, n = hid, 2
			while hid in used:
				hid, n = f"{base}-{n}", n + 1
			attrs = f' id="{hid}"' + attrs
		used.add(hid)
		toc.append((hid, text))
		return f"<h2{attrs}>{inner}</h2>"

	return HEADING.sub(repl, html or ""), toc


def search(query, limit=30):
	"""Published articles whose title, summary, keywords or text contain every word of the query."""
	words = [w for w in re.split(r"\s+", (query or "").strip().lower()) if len(w) >= 2][:6]
	if not words:
		return []
	conditions, values = [], {}
	for i, w in enumerate(words):
		values[f"w{i}"] = f"%{w}%"
		conditions.append(
			f"(lower(title) like %(w{i})s or lower(ifnull(abx_summary,'')) like %(w{i})s"
			f" or lower(ifnull(abx_keywords,'')) like %(w{i})s or lower(ifnull(content,'')) like %(w{i})s)"
		)
	rows = frappe.db.sql(
		f"""select name, title, route, abx_summary, abx_section, category,
			(case when lower(title) like %(w0)s then 2 else 0 end) + (case when lower(ifnull(abx_keywords,'')) like %(w0)s then 1 else 0 end) as score
		from `tabHelp Article` where published = 1 and {' and '.join(conditions)}
		order by score desc, title asc limit {cint(limit)}""",
		values,
		as_dict=True,
	)
	names = {c.name: c.title for c in categories()}
	for r in rows:
		r.url = "/" + r.route
		r.category_title = names.get(r.category, "")
	return rows


@frappe.whitelist(allow_guest=True, methods=["GET"])
@rate_limit(limit=60, seconds=60)
def search_api(q=None):
	return [
		{"title": r.title, "url": r.url, "summary": r.abx_summary or "", "section": r.abx_section or "", "category": r.category_title}
		for r in search(q, limit=12)
	]


@frappe.whitelist(allow_guest=True, methods=["POST"])
@rate_limit(limit=20, seconds=3600)
def feedback(article, helpful):
	"""Was this helpful? Counts once per visitor and article (per hour), in Frappe's own counters."""
	name = frappe.db.get_value("Help Article", {"name": article, "published": 1})
	if not name:
		frappe.throw(_("Article not found."), frappe.DoesNotExistError)
	key = f"abx_help_vote:{frappe.local.request_ip}:{name}"
	if frappe.cache().get_value(key):
		return {"ok": True, "counted": False}
	frappe.cache().set_value(key, 1, expires_in_sec=3600)
	field = "helpful" if cint(helpful) else "not_helpful"
	frappe.db.sql(f"update `tabHelp Article` set `{field}` = ifnull(`{field}`, 0) + 1 where name = %s", name)
	return {"ok": True, "counted": True}


def counts_by_product():
	return {c.product: c.articles for c in categories() if c.product}


def latest_release_notes(category_name, limit=10, content=False):
	"""Newest first; content=True adds each note's text, for pages that open notes in place."""
	rows = frappe.get_all(
		"Help Article",
		filters={"published": 1, "category": category_name, "abx_section": SECTION_LABEL["release-notes"]},
		fields=ARTICLE_FIELDS + (["content"] if content else []),
		order_by="abx_order desc, creation desc",
		limit=limit,
	)
	for r in rows:
		r.url = "/" + r.route
	return rows


def verified_label(value):
	return getdate(value).strftime("%-d %B %Y") if value else ""


def clear_cache(*args, **kwargs):
	frappe.cache().delete_value("abx_help_categories")
