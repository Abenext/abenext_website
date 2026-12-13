"""Legal policies: drafts written in the repository (legal_content/<slug>.html), reviewed and published in Desk.

- Abenext Legal Policy holds each policy with its revision and effective date. Only published ones are public;
  staff can preview drafts. A draft with highlighted gaps (class "abx-todo") can't be published.
- `sync_content` loads the repository drafts. It never overwrites a published policy or one edited in Desk.
- `link_portal_policies` points the customer portal's policy list (Abenext Portal Settings) (registration and checkout acceptance)
  at the published policies and their current revision.

    bench --site <site> execute abenext_website.legal.sync_content
    bench --site <site> execute abenext_website.legal.link_portal_policies
"""

import hashlib
import json
import os

import frappe

CONTENT_DIR = os.path.join(os.path.dirname(__file__), "legal_content")
CACHE_KEY = "abx_legal_published"

# which policies customers accept, and where (Abenext Policy "accept_at")
ACCEPT_AT = {
	"terms": "Registration and checkout",
	"privacy": "Registration and checkout",
	"licensing": "Checkout",
	"refunds": "Checkout",
	"acceptable-use": "Checkout",
}


def _exists():
	return frappe.db.table_exists("Abenext Legal Policy")


def _parse(path):
	raw = open(path, encoding="utf-8").read()
	head, _sep, body = raw.partition("\n---\n")
	meta = json.loads(head)
	meta["content"] = body.strip()
	meta["slug"] = os.path.splitext(os.path.basename(path))[0]
	meta["source"] = "legal_content/%s.html#%s" % (meta["slug"], hashlib.sha1(raw.encode()).hexdigest()[:10])
	return meta


def sync_content(commit=True):
	"""Create or refresh draft policies from the repository. Returns what happened per policy."""
	out = {}
	for fn in sorted(os.listdir(CONTENT_DIR)):
		if not fn.endswith(".html"):
			continue
		m = _parse(os.path.join(CONTENT_DIR, fn))
		name = frappe.db.get_value("Abenext Legal Policy", {"slug": m["slug"]})
		if name:
			doc = frappe.get_doc("Abenext Legal Policy", name)
			if doc.status != "Draft" or not (doc.source or "").startswith("legal_content/"):
				out[m["slug"]] = "kept (published or edited in Desk)"
				continue
			if doc.source == m["source"]:
				out[m["slug"]] = "unchanged"
				continue
			action = "updated"
		else:
			doc = frappe.new_doc("Abenext Legal Policy")
			doc.slug, doc.status = m["slug"], "Draft"
			action = "created"
		doc.update({k: m.get(k) for k in ("title", "revision", "summary", "owner_notes", "footer_order")})
		doc.content, doc.source = m["content"], m["source"]
		doc.flags.from_repository = True
		doc.save(ignore_permissions=True)
		out[m["slug"]] = action
	if commit:
		frappe.db.commit()
	clear_cache()
	return out


def published():
	"""Published policies, cached: [{slug, title, revision, effective_date, url}] in footer order."""
	if not _exists():
		return []
	rows = frappe.cache().get_value(CACHE_KEY)
	if rows is None:
		rows = frappe.get_all(
			"Abenext Legal Policy",
			filters={"status": "Published"},
			fields=["slug", "title", "revision", "effective_date", "summary"],
			order_by="footer_order asc, title asc",
		)
		for r in rows:
			r["url"] = "/legal/" + r["slug"]
			r["effective_date"] = str(r["effective_date"] or "")
		frappe.cache().set_value(CACHE_KEY, rows)
	return [frappe._dict(r) for r in rows]


def get(slug, preview=False):
	if not _exists():
		return None
	filters = {"slug": slug} if preview else {"slug": slug, "status": "Published"}
	name = frappe.db.get_value("Abenext Legal Policy", filters)
	return frappe.get_doc("Abenext Legal Policy", name) if name else None


def can_preview():
	return frappe.session.user != "Guest" and bool({"System Manager", "Website Manager"} & set(frappe.get_roles()))


def clear_cache():
	frappe.cache().delete_value(CACHE_KEY)


def link_portal_policies(commit=True):
	"""Fill Abenext Portal Settings > Policies with the published policies customers accept, at their current revision."""
	dt = "Abenext Portal Settings"
	if not frappe.db.exists("DocType", dt) or not frappe.get_meta(dt).has_field("policies"):
		return "Abenext Portal Settings has no policy list on this site."
	ps = frappe.get_single(dt)
	keep = [r for r in ps.policies if not (r.url or "").startswith("/legal/")]
	ps.set("policies", [])
	for r in keep:
		ps.append("policies", r.as_dict())
	added = []
	for p in published():
		if p.slug in ACCEPT_AT:
			ps.append("policies", {"policy": p.slug, "title": p.title, "url": p.url, "version": p.revision, "accept_at": ACCEPT_AT[p.slug]})
			added.append(f"{p.title} {p.revision}")
	ps.save(ignore_permissions=True)
	if commit:
		frappe.db.commit()
	return added or "No published policies to link yet."
