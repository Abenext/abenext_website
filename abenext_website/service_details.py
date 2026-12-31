"""The long version of each service page (site_content.py keeps the short facts used in menus, cards and solutions).

overview  opening paragraphs
signs     situations in which a business needs the service; the first also appears on /services
covers    (icon, title, text): what the work includes
needs     what the client provides
gets      what the client has at the end
faq       questions added to the ones in site_content.SERVICE_PAGES

Prices, response times, guarantees and figures are never written here: they're agreed per project.
"""

SERVICE_DETAILS = {
	"erpnext-implementation": {
		"overview": [
			"ERPNext can run accounts, buying, selling, stock, manufacturing and more in one system. How well it works for you depends on how it's set up: the chart of accounts, the way items are named, who approves what, and which reports people rely on.",
			"We start with your process, not with the software. Each department shows us how work happens today, we agree in writing how it will run in ERPNext, and only then do we configure it, load your data and train your team.",
		],
		"signs": [
			"Accounts, stock and orders live in separate files or programs",
			"Month-end means collecting figures from several people",
			"Stock in the system and stock in the store don't agree",
			"Approvals happen by phone or message and leave no record",
		],
		"covers": [
			("landmark", "Accounts and finance", "Chart of accounts, cost centres, taxes, payment terms, bank accounts and opening balances."),
			("cart", "Buying and selling", "Suppliers, customers, price lists, quotations, orders, deliveries and invoices."),
			("package", "Stock and warehouses", "Items, units, warehouses, batches or serial numbers, and stock valuation."),
			("factory", "Manufacturing", "BOMs, work orders, job cards and production costing, where you make what you sell."),
			("shield-check", "Roles and approvals", "Who can see, enter, approve and cancel, set up department by department."),
			("users", "Training and go-live", "Your team trained on its own data, with our support through the first closing."),
		],
		"needs": ["One person who can decide on questions between departments", "Time with each department for the workshops", "Your lists of customers, suppliers and items, and closing balances", "Samples of the documents and reports you use now"],
		"gets": ["A written plan of modules, roles and approvals", "ERPNext configured with your data loaded and checked", "Users set up with the right access", "A trained team and support through the first closing"],
		"faq": [
			("Do we have to start every module at once?", "No. Many businesses start with accounts, buying, selling and stock, then add manufacturing or other areas once the first part runs well. We agree the order with you in the plan."),
			("How long does it take?", "It depends on how many departments, companies and special processes are involved, and on how ready your data is. You get a timeline with the plan, after the workshops."),
			("What if ERPNext doesn't cover one of our processes?", "We point it out during the workshops. You then choose between adjusting the process and adding a customization, which we scope separately."),
		],
	},
	"erpnext-customization": {
		"overview": [
			"Standard ERPNext covers a lot, but most businesses have a few steps that are their own: a production form, a costing method, a slip the factory needs, a report management asks for every morning.",
			"We add those steps without breaking the rest. Changes go into a separate app that's versioned and can be moved between sites, and standard ERPNext stays as it is wherever possible, so later upgrades stay simple.",
		],
		"signs": [
			"Your team keeps a spreadsheet beside ERPNext",
			"One job needs entries in several different forms",
			"The report you need has to be put together by hand",
			"Printed documents don't match what customers or auditors expect",
		],
		"covers": [
			("clipboard-check", "Forms and fields", "New fields, or one form that replaces several entries, with checks that stop wrong data."),
			("chart", "Reports", "Reports with your columns, filters and totals, taken from live ERPNext data."),
			("printer", "Print formats", "Invoices, orders, slips and labels laid out the way your business prints them."),
			("git-branch", "Workflows and approvals", "Steps, conditions and approvers that follow your own rules."),
			("refresh-cw", "Automatic entries", "Stock entries, journals and other documents created when a form is submitted."),
			("layers", "Custom Frappe apps", "A separate module when a process is too different for standard forms."),
		],
		"needs": ["An example of the document, sheet or report used today", "Someone who does the work daily, to check the result", "A copy of your site, or access to make one", "Your approval of the specification before we build"],
		"gets": ["A written specification", "The changes in a versioned app, not loose in the database", "A tested copy to try before it goes live", "A rollback plan for the deployment"],
		"faq": [
			("Can you change customizations another team made?", "Yes. We review them first, tell you what's safe to keep and what may cause trouble in an upgrade, and then agree the changes."),
			("Is customization always the right answer?", "No. If a standard ERPNext setting or report does the job, we'll tell you. Less custom code means less to maintain."),
		],
	},
	"frappe-development": {
		"overview": [
			"Frappe is the framework ERPNext is built on. It provides users, permissions, forms, reports, a web portal and an API, so an application built on it starts with the basics already in place.",
			"That makes it a good fit for a process with its own documents and steps. The result works alongside ERPNext and shares its customers, items and accounts, or runs on its own if you don't use ERPNext.",
		],
		"signs": [
			"An important process has no home in any system",
			"Shop-floor or field staff need a much simpler screen",
			"Customers should be able to order, upload or track by themselves",
			"Entries are typed once in one tool and again in ERPNext",
		],
		"covers": [
			("database", "Documents and data", "Your own document types, linked to customers, items and accounts in ERPNext."),
			("smartphone", "Operator screens", "Simple boards and screens for the people doing the work, on a phone or a tablet."),
			("globe", "Portal and website pages", "Pages where customers can sign in, place orders or follow progress."),
			("chart", "Reports and dashboards", "The numbers your managers ask for, from the same data."),
			("lock", "Roles and permissions", "Each person sees and changes only what their job needs."),
			("code", "Tests and versions", "Versioned code with tests, so later changes are made safely."),
		],
		"needs": ["A walk-through of the process as it happens today", "The papers, sheets or messages it runs on now", "A few users to try early versions", "Decisions on who may do what"],
		"gets": ["An agreed outline of the documents and steps", "A working Frappe app on your site", "Roles and permissions set up", "Documented deployment and a team that maintains it"],
		"faq": [
			("Do we need ERPNext to use a Frappe app?", "No. Frappe apps can run on their own. If you use ERPNext, the app can share its data."),
			("Can we start small?", "Yes. We usually begin with the part that saves the most work, put it into use and extend it from there."),
		],
	},
	"erpnext-data-migration": {
		"overview": [
			"A new system is only trusted if its first numbers are right. If opening balances are off or items appear twice, people go back to their spreadsheets.",
			"We move your data in stages: export, clean, map, load into a test copy, compare with the old system, and load into the live site only when the totals agree. The same approach covers upgrades from an older ERPNext version.",
		],
		"signs": [
			"You're leaving another accounting or ERP system",
			"Your records are spread over spreadsheets",
			"Your ERPNext version is old and hard to upgrade",
			"The same customer or item exists under several names",
		],
		"covers": [
			("users", "Masters", "Customers, suppliers, items, accounts, price lists and employees."),
			("scale", "Opening balances", "Ledger balances, stock quantities and values, and unpaid invoices on both sides."),
			("file-text", "Open documents", "Orders and other documents still in progress on the day you switch."),
			("search", "Cleaning", "Duplicates, missing fields and inconsistent names found and fixed before loading."),
			("refresh-cw", "Version upgrades", "Older ERPNext sites upgraded on a copy first, custom changes included."),
			("circle-check", "Reconciliation", "Trial balance, stock value, receivables and payables compared with the old system."),
		],
		"needs": ["An export from, or access to, your current system", "The cut-off date for closing balances", "A person from accounts to confirm the totals", "Decisions on how much history to bring across"],
		"gets": ["Clean masters without duplicates", "Opening balances that agree with your old system", "A record of what was moved and how fields were mapped", "A tested copy before the live load"],
		"faq": [
			("Should we move all our old transactions?", "Often it's better not to. Opening balances and open documents are enough to start, and the old system stays available for reference. If you need history for reports, we agree which years and in what detail."),
			("Can we keep working during the migration?", "Yes. The work is done on a copy. Only the final load needs a short pause, planned with you."),
		],
	},
	"erpnext-integrations": {
		"overview": [
			"When two systems don't talk to each other, a person ends up copying between them. That takes time, and mistakes show up days later.",
			"We connect ERPNext with the other system so data moves by itself. Every transfer is logged, failed ones are tried again, and someone is alerted when a transfer needs attention.",
		],
		"signs": [
			"Orders from your website are typed into ERPNext",
			"Staff export from one system to upload into another",
			"Two systems show different figures for the same thing",
			"You find out about failed transfers from customers",
		],
		"covers": [
			("cart", "Websites and order channels", "Orders, customers and stock levels exchanged with your website or shop."),
			("receipt-text", "Government and tax systems", "Invoices reported through official APIs, with the reply saved on the document."),
			("message-circle", "Messages", "WhatsApp, email and social messages brought into the system as leads or updates."),
			("truck", "Other business software", "Any system with a documented API, in one direction or both."),
			("activity", "Logs and retries", "Each transfer recorded, and tried again if the other side is down."),
			("circle-alert", "Alerts", "The right person told when something needs a decision."),
		],
		"needs": ["The name and API documentation of the other system", "Access or keys, and a test account if there is one", "Rules for which system is right when they differ", "Someone to contact when a transfer needs a decision"],
		"gets": ["A map of which data moves, where and when", "The integration as an app on your site", "A log of every transfer", "Alerts for the ones that fail"],
		"faq": [
			("What if the other system has no API?", "Sometimes files can be imported and exported on a schedule instead. We check what's possible before you commit to anything."),
			("What happens if the connection drops?", "The transfer is logged and tried again. If it still fails, someone is alerted, and nothing disappears without a trace."),
		],
	},
	"fbr-e-invoicing": {
		"overview": [
			"Businesses that must report sales invoices to FBR often end up entering each invoice twice: once in their own system and once for FBR.",
			"We add the reporting to ERPNext itself. Your team creates a sales invoice as usual, it's sent to FBR from there, and the FBR invoice number is saved back on the same invoice. The integration is live with clients in Pakistan.",
		],
		"signs": [
			"Your invoices must be reported to FBR",
			"Invoices are typed a second time for reporting",
			"FBR invoice numbers are copied by hand",
			"Item codes and tax rates differ between systems",
		],
		"covers": [
			("key-round", "Integration details", "Your FBR integration details set up with you and stored in your own site."),
			("settings-2", "Field mapping", "Customers, items, units, HS codes and taxes matched to what FBR expects."),
			("clipboard-check", "Test mode", "Sample invoices sent in FBR's test mode and checked before going live."),
			("send", "Reporting", "Sales invoices sent to FBR straight from ERPNext."),
			("receipt-text", "FBR invoice number", "Saved back on each invoice, ready for your print format."),
			("circle-alert", "Rejected invoices", "FBR's reply reviewed, so your team knows what to correct."),
		],
		"needs": ["Your FBR registration and integration details", "Correct tax numbers for the customers you invoice", "Item codes and tax rates confirmed by your tax adviser", "An ERPNext site, or we set one up"],
		"gets": ["ERPNext connected to FBR", "Invoice fields and taxes set up to match", "Test invoices checked before go-live", "FBR invoice numbers on your sales invoices"],
		"faq": [
			("Do we need to change how we make invoices?", "Your team keeps making sales invoices in ERPNext. Some fields that FBR requires may need to be filled in where they were left empty before."),
			("Do you give tax advice?", "No. We set up the system. Which rates and codes apply to your business is for your tax adviser to confirm."),
		],
	},
	"cloud-hosting": {
		"overview": [
			"ERPNext needs a server that someone looks after: security updates, backups, certificates, disk space, and a person who notices when something slows down.",
			"We run that for you. Your site gets a server sized for your users and data, and the same team that knows your ERPNext also looks after the machine it runs on.",
		],
		"signs": [
			"ERPNext runs on an office computer",
			"Nobody is sure when the last backup was made",
			"The site gets slow and nobody knows why",
			"Updates are put off because they feel risky",
		],
		"covers": [
			("server", "Server setup", "A server sized for your users and data, with ERPNext installed and configured."),
			("lock", "SSL and domain", "Your own web address with a certificate that's kept up to date."),
			("database", "Backups", "Regular backups of the database and files. How often, and how long they're kept, is agreed with you."),
			("activity", "Monitoring", "Uptime, disk space and load watched, so problems are seen early."),
			("refresh-cw", "Updates", "Frappe, ERPNext and your apps updated at a time that suits you."),
			("truck", "Moving your site", "An existing ERPNext site moved across with its data and files."),
		],
		"needs": ["The number of users and roughly how much data you have", "The web address you want to use", "Access to the current server, if you have a site", "A time when the site may be paused for the move"],
		"gets": ["ERPNext running on a managed server", "Your own address with SSL", "Regular backups", "One team for both the server and ERPNext"],
		"faq": [
			("Who owns the data?", "You do. You can ask for a copy of your database and files."),
			("Can you move us from another host?", "Yes. We set up the new server, move a copy, let you check it, and then switch the address over."),
		],
	},
	"support": {
		"overview": [
			"After go-live, questions keep coming: an entry that won't submit, a report that looks wrong, a new branch, a new rule from management.",
			"Our support covers all of that with people who know your setup. Problems are reproduced on a copy, fixed in the app rather than patched on the live site, and deployed with a way back.",
		],
		"signs": [
			"Small problems wait for weeks",
			"The person who set up ERPNext has left",
			"Nobody dares to upgrade",
			"The same question comes up every month-end",
		],
		"covers": [
			("life-buoy", "Problems and errors", "Found, explained and fixed, with the cause and not only the symptom."),
			("info", "Questions", "Help for your users on how to do something properly in ERPNext."),
			("pencil-ruler", "Small changes", "New fields, reports, print formats and permissions as your business changes."),
			("rocket", "Upgrades", "New versions tried on a copy, checked with you and then installed."),
			("search", "Review of an existing site", "If someone else built it, we look at the setup and custom code first."),
			("shield-check", "Safe deployment", "Every change with a rollback plan."),
		],
		"needs": ["One or two people who collect requests", "Screenshots and the document number for each problem", "Access to the site, and a copy for testing", "An agreed time for updates"],
		"gets": ["A team that knows your setup", "Fixes tested on a copy first", "Upgrades planned with you", "Support terms in writing"],
		"faq": [
			("Do you support sites you didn't build?", "Yes. We start with a review, so we know the setup and any custom code before we change something."),
			("How do we send a request?", "Through the contact form or by email. Include what you were doing, the document number and a screenshot."),
		],
	},
}  # fmt: skip
