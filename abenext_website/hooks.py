app_name = "abenext_website"
app_title = "Abenext Website"
app_publisher = "Abenext"
app_description = "Abenext company website"
app_email = "hello@abenext.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "abenext_website",
# 		"logo": "/assets/abenext_website/logo.png",
# 		"title": "Abenext Website",
# 		"route": "/abenext_website",
# 		"has_permission": "abenext_website.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/abenext_website/css/abenext_website.css"
# app_include_js = "/assets/abenext_website/js/abenext_website.js"

# include js, css files in header of web template
# web_include_css = "/assets/abenext_website/css/abenext_website.css"
# web_include_js = "/assets/abenext_website/js/abenext_website.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "abenext_website/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "abenext_website/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "abenext_website.utils.jinja_methods",
# 	"filters": "abenext_website.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "abenext_website.install.before_install"
# after_install = "abenext_website.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "abenext_website.uninstall.before_uninstall"
# after_uninstall = "abenext_website.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "abenext_website.utils.before_app_install"
# after_app_install = "abenext_website.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "abenext_website.utils.before_app_uninstall"
# after_app_uninstall = "abenext_website.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "abenext_website.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"abenext_website.tasks.all"
# 	],
# 	"daily": [
# 		"abenext_website.tasks.daily"
# 	],
# 	"hourly": [
# 		"abenext_website.tasks.hourly"
# 	],
# 	"weekly": [
# 		"abenext_website.tasks.weekly"
# 	],
# 	"monthly": [
# 		"abenext_website.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "abenext_website.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "abenext_website.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "abenext_website.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["abenext_website.utils.before_request"]
# after_request = ["abenext_website.utils.after_request"]

# Job Events
# ----------
# before_job = ["abenext_website.utils.before_job"]
# after_job = ["abenext_website.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"abenext_website.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

home_page = "home"

# Used by the email signature (templates/emails/email_footer.html) and www/message.html
jinja = {"methods": ["abenext_website.emails.abx_email_contact", "abenext_website.routing.abx_message_page"]}
# Any value switches the signature on; its text is in the template. Without this it would depend on ERPNext's own line.
default_mail_footer = "Abenext"

# Customers who land on a Desk address go to their portal
before_request = ["abenext_website.routing.customers_to_portal"]

website_route_rules = [
	{"from_route": "/work/<slug>", "to_route": "work_detail"},
	{"from_route": "/products/<slug>", "to_route": "products/product"},
	{"from_route": "/services/<slug>", "to_route": "services/service"},
	{"from_route": "/industries/<slug>", "to_route": "industries/industry"},
	{"from_route": "/solutions/<slug>", "to_route": "solutions/solution"},
	{"from_route": "/help/<category>", "to_route": "help/category"},
	{"from_route": "/help/<category>/<article>", "to_route": "help/article"},
	{"from_route": "/legal/<policy>", "to_route": "legal/policy"},
	{"from_route": "/releases", "to_route": "release_notes"},
	{"from_route": "/releases/<category>", "to_route": "release_notes/category"},
]

# Frappe's own knowledge base pages: the Help Center replaces them.
website_redirects = [
	{"source": r"/kb", "target": "/help"},
	{"source": r"/kb/(.*)", "target": "/help"},
	# Release notes moved to /releases; old links keep working
	{"source": r"/release-notes", "target": "/releases"},
	{"source": r"/release-notes/(.*)", "target": r"/releases/\1"},
]

doc_events = {
	"Help Article": {
		"validate": "abenext_website.help.article_validate",
		"on_update": "abenext_website.help.clear_cache",
		"on_trash": "abenext_website.help.clear_cache",
	},
}
