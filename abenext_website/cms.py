"""One-time setup for the website content forms.

Run once after the forms are installed:
    bench --site abenext.com execute abenext_website.cms.import_current_content

It copies the built-in projects and website text into the forms. Records that already exist are left alone,
so running it again never overwrites edits made in the desk.
"""

import frappe

from abenext_website.projects import ASSET, PROJECTS
from abenext_website.website import SITE_DEFAULTS, existing_images

KIND_LABELS = {"std": "Standard ERPNext", "custom": "Custom build", "auto": "Automation", "report": "Report or print"}


def import_current_content():
	imgs = existing_images()
	created, skipped = [], []
	for order, p in enumerate(PROJECTS, start=1):
		if frappe.db.exists("Website Project", p["slug"]):
			skipped.append(p["slug"])
			continue
		own = "projects/%s.webp" % p["slug"]
		photo = own if own in imgs else (p.get("image") if p.get("image") in imgs else "")
		doc = frappe.get_doc({
			"doctype": "Website Project",
			"slug": p["slug"],
			"tab_label": p["tab"],
			"industry": p["industry"],
			"icon": p["icon"],
			"featured": 1 if p.get("featured") else 0,
			"show_on_website": 1,
			"display_order": order * 10,
			"title": p["title"],
			"challenge": p["challenge"],
			"result": p["result"],
			"live_link": p.get("link") or "",
			"photo": (ASSET + photo) if photo else "",
			"photo_note": p.get("photo_note") or "Illustrative photo",
			"banner_focus": p.get("focus") or "center 35%",
			"banner_split": 1 if p.get("banner_left") else 0,
			"cover_colours": p.get("fallback") or "",
			"steps": [{"step_kind": KIND_LABELS[s["kind"]], "icon": s["icon"], "title": s["title"], "description": s["text"]} for s in p["steps"]],
			"delivered": [{"deliverable": d} for d in p["delivered"]],
			"gallery": [{"image": ASSET + g} for g in sorted(i for i in imgs if i.startswith("projects/%s/" % p["slug"]))],
		})
		doc.insert(ignore_permissions=True)
		created.append(p["slug"])

	settings = frappe.get_single("Abenext Website Settings")
	changed = False
	for key, value in SITE_DEFAULTS.items():
		if value and not settings.get(key):
			settings.set(key, value)
			changed = True
	if changed:
		settings.flags.ignore_permissions = True
		settings.save()

	frappe.db.commit()
	frappe.website.utils.clear_cache()
	print("Projects created: %d %s" % (len(created), ", ".join(created)))
	print("Projects already there (left unchanged): %d %s" % (len(skipped), ", ".join(skipped)))
	print("Website settings filled: %s" % ("yes" if changed else "already filled"))
