"""Project case studies shown on the website.

Clients are described generically, except The Threads Co (agreed to be named) and Design 360 Tshirts (our own business).
Never name suppliers.
Screenshots for a gallery: public/images/projects/<slug>/*.webp|png|jpg, shown in file-name order.
Step kinds: "std" standard ERPNext, "custom" built by Abenext, "auto" automation, "report" report or print.
Only list what was actually delivered.
Banner: "focus" sets the CSS object-position (default "center 35%"); "banner_left" keeps the photo on the right and the title on a solid left panel.
Photos: public/images/projects/<slug>.webp is used if present, otherwise "image" (shared industry photo), otherwise the gradient.
"""

PROJECTS = [
	{
		"slug": "threads-co",
		"image": "industries/manufacturing.webp",
		"fallback": "linear-gradient(135deg,#A90B40,#F2115C)",
		"tab": "The Threads Co",
		"icon": "droplet",
		"featured": True,
		"industry": "Yarn dyeing",
		"title": "A complete yarn dyeing system for The Threads Co",
		"challenge": "Dyeing orders, colour recipes and machine runs were managed outside the ERP, with a separate item for every colour and no manufacturing in the system.",
		"steps": [
			{"icon": "cart", "kind": "std", "title": "Sales Order", "text": "Yarn ordered once, then colours allocated per line."},
			{"icon": "flask", "kind": "custom", "title": "Colour recipe", "text": "Works like a BOM: dyes and chemicals calculated by liquor ratio."},
			{"icon": "calendar", "kind": "custom", "title": "Dyeing plan", "text": "Machine-wise planning against each machine's capacity."},
			{"icon": "split", "kind": "custom", "title": "Work order and lots", "text": "Same colour and count combined; split into lots per machine run."},
			{"icon": "settings-2", "kind": "custom", "title": "Dyeing floor", "text": "Operators receive and send lots from process to process."},
			{"icon": "package", "kind": "custom", "title": "QC and packing", "text": "Lots passed or re-processed, then packed into cones and cartons."},
		],
		"delivered": [
			"Custom Frappe app built for dyeing",
			"Colours as an inventory dimension, not thousands of items",
			"Lot numbers traceable for customer complaints",
			"Separate operator screens and roles for the shop floor",
		],
		"result": "Dyeing production running in ERPNext, live since November 2026.",
	},
	{
		"slug": "design-360",
		"image": "",
		"fallback": "linear-gradient(135deg,#151515,#FF641E)",
		"focus": "right top",
		"photo_note": "Design 360 Tshirts product photo",
		"banner_left": True,
		"tab": "Design 360 Tshirts",
		"icon": "printer",
		"featured": True,
		"industry": "Custom printing, Dubai",
		"title": "Website and order management for Design 360 Tshirts",
		"challenge": "A Dubai T-shirt printing business was getting enquiries on WhatsApp, Facebook and Instagram, but slow replies and manual follow-ups meant most of them never became orders.",
		"steps": [
			{"icon": "pencil-ruler", "kind": "custom", "title": "Design online", "text": "Customers pick a garment, upload artwork and see live prices for their quantity."},
			{"icon": "message-circle", "kind": "custom", "title": "One inbox", "text": "WhatsApp, Facebook and Instagram messages arrive as leads in one inbox, with auto replies."},
			{"icon": "clipboard-check", "kind": "custom", "title": "Proof and approval", "text": "Mockups shared on WhatsApp, revisions tracked until the customer approves."},
			{"icon": "banknote", "kind": "std", "title": "50% advance", "text": "Advance recorded before printing starts."},
			{"icon": "printer", "kind": "custom", "title": "Production", "text": "Order sent to the production partner, with status updated in the order system."},
			{"icon": "truck", "kind": "custom", "title": "Delivery and tracking", "text": "Courier tracking number saved and shared; customers can check on Track Order."},
			{"icon": "chart", "kind": "report", "title": "Balance and profit", "text": "Balance on delivery and profit per order in ERPNext accounts."},
		],
		"delivered": [
			"New website, design360tshirts.ae, with 22 service pages",
			"Online designer with live quantity pricing",
			"WhatsApp connected to the system and still usable on phones",
			"Order management system as a custom Frappe app",
		],
		"result": "Website and order system live, from first message to delivery.",
		"link": "https://design360tshirts.ae/",
	},
	{
		"slug": "aluminium",
		"image": "",
		"fallback": "linear-gradient(135deg,#14243D,#526178)",
		"tab": "Aluminium manufacturer",
		"icon": "factory",
		"industry": "Aluminium extrusion",
		"title": "From SAP to ERPNext for an aluminium extrusion manufacturer",
		"challenge": "Finance, HR and a multi-stage manufacturing process had to move off SAP, with costing that reflects real dies, departments and overheads.",
		"steps": [
			{"icon": "database", "kind": "std", "title": "Move from SAP", "text": "Accounts, HR and master data set up in ERPNext."},
			{"icon": "flame", "kind": "custom", "title": "Casting", "text": "Casting production form posts manufacture entries."},
			{"icon": "factory", "kind": "custom", "title": "Extrusion", "text": "Simple entry form for extrusion output by profile."},
			{"icon": "layers", "kind": "custom", "title": "Anodizing and coating", "text": "Daily production for finishing processes."},
			{"icon": "hammer", "kind": "custom", "title": "Die costing", "text": "Die manufacturing and repair costs with a die ledger."},
			{"icon": "chart", "kind": "report", "title": "Cost per kg", "text": "Actual overhead cost per kg, in detail and summary views."},
		],
		"delivered": [
			"Accounts, HR and manufacturing on one system",
			"Custom app for casting, extrusion and finishing",
			"Die-level costing from the BOM",
			"Department-wise overhead costing from the ledger",
		],
		"result": "Live on ERPNext in about three months.",
	},
	{
		"slug": "home-textiles",
		"image": "",
		"fallback": "linear-gradient(135deg,#C20D49,#FF759F)",
		"tab": "Home textile maker",
		"icon": "scissors",
		"industry": "Home textiles",
		"title": "Costing to production for a home textile manufacturer",
		"challenge": "Product costing lived in Excel, and knitting and cutting were tracked in paper registers, disconnected from orders.",
		"steps": [
			{"icon": "calculator", "kind": "custom", "title": "Costing sheet", "text": "Fabrics, accessories, elastic and processing charges in one sheet."},
			{"icon": "cart", "kind": "std", "title": "Sales Order", "text": "Orders created from the approved costing."},
			{"icon": "layers", "kind": "auto", "title": "BOM and Work Order", "text": "Built from the costing, including second fabrics."},
			{"icon": "clipboard-check", "kind": "report", "title": "Material planning", "text": "Required vs in progress vs in stock, with material requests."},
			{"icon": "settings-2", "kind": "custom", "title": "Knitting board", "text": "Produce and transfer from one board per work order."},
			{"icon": "scissors", "kind": "custom", "title": "Cutting board", "text": "Receive and transfer with the client's own formulas."},
		],
		"delivered": [
			"Costing sheet that mirrors the client's Excel",
			"Production boards instead of long forms",
			"Material shortages visible before production",
		],
		"result": "One flow from quotation costing to finished fabric.",
	},
	{
		"slug": "poultry",
		"image": "industries/poultry.webp",
		"fallback": "linear-gradient(135deg,#0B1930,#526178)",
		"tab": "Poultry farm group",
		"icon": "wheat",
		"industry": "Poultry",
		"title": "Daily production and flock costing for a poultry farm group",
		"challenge": "Daily egg production and feed use were hard to post correctly, and each flock's profitability was unclear.",
		"steps": [
			{"icon": "wheat", "kind": "std", "title": "Feed recipes", "text": "Feed set up as BOMs."},
			{"icon": "egg", "kind": "custom", "title": "Daily production", "text": "Egg output entered per row each day."},
			{"icon": "refresh-cw", "kind": "auto", "title": "Stock posting", "text": "Manufacture entries created automatically, feed consumed."},
			{"icon": "package", "kind": "std", "title": "Egg units", "text": "Eggs counted singly, sold in trays and crates."},
			{"icon": "chart", "kind": "custom", "title": "Flock closing", "text": "Profit and loss for each flock."},
		],
		"delivered": [
			"Custom poultry app on ERPNext",
			"Two companies (farms and commission) on one system",
			"Accurate feed consumption from daily entries",
		],
		"result": "Production and flock results recorded in ERPNext every day.",
	},
	{
		"slug": "pharma",
		"image": "industries/pharma.webp",
		"fallback": "linear-gradient(135deg,#C20D49,#FF759F)",
		"tab": "Pharma manufacturer",
		"icon": "pill",
		"industry": "Pharmaceuticals",
		"title": "Batch-controlled orders for a pharmaceutical manufacturer",
		"challenge": "Manufacturing orders and batch details had to follow every sales order line through production.",
		"steps": [
			{"icon": "cart", "kind": "std", "title": "Sales Order", "text": "Customer orders entered as normal."},
			{"icon": "tag", "kind": "custom", "title": "Batch details", "text": "Batch number, manufacture and expiry dates on each line."},
			{"icon": "split", "kind": "custom", "title": "Split batch", "text": "One line split into several batches when needed."},
			{"icon": "printer", "kind": "report", "title": "MO raising slip", "text": "Printed manufacturing order slip from the order."},
			{"icon": "factory", "kind": "std", "title": "Work Order and Job Card", "text": "Batch details carried through production."},
		],
		"delivered": [
			"Custom app for the client's manufacturing order process",
			"Batch details consistent from order to job card",
		],
		"result": "Every batch traceable back to its customer order.",
	},
	{
		"slug": "water-delivery",
		"image": "",
		"fallback": "linear-gradient(135deg,#0B1930,#33445F)",
		"tab": "Water delivery company",
		"icon": "truck",
		"industry": "Water delivery",
		"title": "Dispatch and billing for a water delivery company",
		"challenge": "Daily deliveries, bottle deposits and customer payments had to be recorded quickly and posted correctly to accounts.",
		"steps": [
			{"icon": "file-text", "kind": "custom", "title": "Customer agreement", "text": "Agreement form for each customer."},
			{"icon": "truck", "kind": "custom", "title": "Daily dispatch", "text": "One entry for the day's deliveries."},
			{"icon": "receipt-text", "kind": "custom", "title": "Delivery tickets", "text": "Ticket for every delivery."},
			{"icon": "refresh-cw", "kind": "auto", "title": "Accounting entries", "text": "Sales posted; payments and deposits prepared for review."},
			{"icon": "smartphone", "kind": "custom", "title": "Driver app ready", "text": "Dispatch built to take entries from a drivers' mobile app."},
			{"icon": "chart", "kind": "report", "title": "Operations reports", "text": "Reports from dispatch, tickets and agreements."},
		],
		"delivered": [
			"Custom app for agreements, dispatch and tickets",
			"Automatic accounting with a review step",
		],
		"result": "Live operations running on ERPNext.",
	},
	{
		"slug": "tannery",
		"image": "",
		"fallback": "linear-gradient(135deg,#33445F,#A90B40)",
		"tab": "Leather tannery",
		"icon": "layers",
		"industry": "Leather",
		"title": "Production and labour payables for a leather tannery",
		"challenge": "Each production run used materials and contractor labour that had to be costed and paid accurately.",
		"steps": [
			{"icon": "clipboard-check", "kind": "custom", "title": "Production entry", "text": "Materials and contractor labour on one form."},
			{"icon": "package", "kind": "auto", "title": "Finished goods", "text": "Manufacture entry created on submit."},
			{"icon": "banknote", "kind": "auto", "title": "Labour payables", "text": "Journal entry with each contractor as a party."},
			{"icon": "shield-check", "kind": "custom", "title": "Checks", "text": "Labour quantity can't exceed finished quantity."},
			{"icon": "wallet", "kind": "custom", "title": "Salary disbursement", "text": "Salary journal entries created automatically."},
		],
		"delivered": [
			"One form instead of several separate entries",
			"Contractor balances always up to date",
		],
		"result": "Production, labour and salaries posted from simple forms.",
	},
	{
		"slug": "construction",
		"image": "industries/real-estate.webp",
		"fallback": "linear-gradient(135deg,#000B20,#A90B40)",
		"tab": "Construction supplier",
		"icon": "building-2",
		"industry": "Construction materials",
		"title": "Purchase, transport and profit tracking for a construction materials supplier",
		"challenge": "Material and transport costs came on separate bills, which made true profit per order hard to see.",
		"steps": [
			{"icon": "truck", "kind": "custom", "title": "Material and transport", "text": "Material and transport purchase invoices from one entry."},
			{"icon": "cart", "kind": "std", "title": "Sales Order", "text": "Customer orders with their PO numbers."},
			{"icon": "receipt-text", "kind": "std", "title": "Sales Invoice", "text": "Invoices linked to the customer PO."},
			{"icon": "chart", "kind": "report", "title": "Profit per PO", "text": "Item-wise purchase vs sale and gross profit."},
		],
		"delivered": [
			"Custom app for material purchases with transport",
			"Simple, item-wise profit report",
		],
		"result": "Profit visible per customer order.",
	},
	{
		"slug": "hospital",
		"image": "industries/healthcare.webp",
		"fallback": "linear-gradient(135deg,#33445F,#A8B5C9)",
		"tab": "Hospital",
		"icon": "hospital",
		"industry": "Healthcare",
		"title": "Unified financial reporting for a hospital",
		"challenge": "Payments were spread across appointments, eye OT bookings, dental procedures and lab, each with different columns.",
		"steps": [
			{"icon": "calendar", "kind": "std", "title": "Appointments", "text": "Patient appointments in ERPNext Healthcare."},
			{"icon": "hospital", "kind": "custom", "title": "Eye OT bookings", "text": "Custom booking form for operations."},
			{"icon": "stethoscope", "kind": "std", "title": "Dental and lab", "text": "Procedures and lab tests."},
			{"icon": "chart", "kind": "report", "title": "Financial report", "text": "One report, several views, standard payment columns."},
			{"icon": "printer", "kind": "report", "title": "Print format", "text": "Clean printable version for management."},
		],
		"delivered": [
			"One financial view across every department",
		],
		"result": "Management sees all collections in one place.",
	},
	{
		"slug": "fbr",
		"image": "workspace.webp",
		"fallback": "linear-gradient(135deg,#14243D,#C20D49)",
		"tab": "FBR e-invoicing",
		"icon": "receipt-text",
		"industry": "Tax compliance",
		"title": "FBR e-invoicing for businesses in Pakistan",
		"challenge": "Sales invoices must be reported to FBR, without retyping them in another system.",
		"steps": [
			{"icon": "receipt-text", "kind": "std", "title": "Sales Invoice", "text": "Invoice created in ERPNext as usual."},
			{"icon": "send", "kind": "auto", "title": "Sent to FBR", "text": "Invoice sent to FBR straight from ERPNext."},
			{"icon": "check", "kind": "auto", "title": "FBR number saved", "text": "FBR invoice number stored on the invoice."},
		],
		"delivered": [
			"Integration that works inside ERPNext", "Invoices sent from the sales invoice itself", "FBR invoice number saved on each invoice",
		],
		"result": "Live with clients in Pakistan.",
	},
]

KINDS = [
	("std", "Standard ERPNext"),
	("custom", "Custom build"),
	("auto", "Automation"),
	("report", "Report or print"),
]


KIND_CODES = {"Standard ERPNext": "std", "Custom build": "custom", "Automation": "auto", "Report or print": "report"}
ASSET = "/assets/abenext_website/images/"

try:
	import frappe
except ImportError:  # allows rendering tests outside a bench
	frappe = None


def _from_database():
	"""Projects entered in the Website Project form, or None when the form isn't installed or is empty."""
	if not frappe or not getattr(frappe.local, "site", None):
		return None
	try:
		if not frappe.db.table_exists("Website Project"):
			return None
		names = frappe.get_all("Website Project", filters={"show_on_website": 1}, order_by="display_order asc, creation asc", pluck="name")
		if not names and not frappe.db.count("Website Project"):
			return None
	except Exception:
		return None
	out = []
	for name in names:
		d = frappe.get_cached_doc("Website Project", name)
		out.append({
			"slug": d.slug or d.name,
			"tab": d.tab_label,
			"icon": d.icon or "layers",
			"featured": bool(d.featured),
			"industry": d.industry,
			"title": d.title,
			"challenge": d.challenge,
			"result": d.result,
			"link": d.live_link or "",
			"focus": d.banner_focus or "center 35%",
			"banner_left": bool(d.banner_split),
			"fallback": d.cover_colours or "linear-gradient(135deg,#14243D,#C20D49)",
			"photo_url": d.photo or "",
			"photo_note": d.photo_note or "Illustrative photo",
			"steps": [{"icon": s.icon or "settings-2", "kind": KIND_CODES.get(s.step_kind, "custom"), "title": s.title, "text": s.description} for s in d.steps],
			"delivered": [x.deliverable for x in d.delivered],
			"gallery": [g.image for g in d.gallery if g.image],
		})
	return out


def with_media(imgs):
	"""Projects ready for the templates: from the Website Project form if used, otherwise the built-in list."""
	db = _from_database()
	if db is not None:
		return db
	out = []
	for p in PROJECTS:
		q = dict(p)
		own = "projects/%s.webp" % p["slug"]
		if own in imgs:
			photo = own
		elif p.get("image") and p["image"] in imgs:
			photo = p["image"]
		else:
			photo = ""
		q["photo_url"] = (ASSET + photo) if photo else ""
		q["gallery"] = [ASSET + i for i in sorted(i for i in imgs if i.startswith("projects/%s/" % p["slug"]))]
		q.setdefault("photo_note", "Illustrative photo")
		out.append(q)
	return out


def get_project(slug, imgs):
	for q in with_media(imgs):
		if q["slug"] == slug:
			return q
	return None
