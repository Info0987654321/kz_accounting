# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026, Almaty Healthcare (https://healthcare.almaty.one)
# For license information, please see license.txt

app_name = "kz_accounting"
app_title = "KZ Accounting"
app_publisher = "AlmatyOne"
app_description = "Accounting and Tax Localization for Kazakhstan"
app_email = "info@almaty.one"
app_license = "mit"
app_logo_url = "/assets/kz_accounting/images/buhkz.png"

website_context = {
	"favicon": "/assets/kz_accounting/images/buh_favicon.ico",
	"splash_image": "/assets/kz_accounting/images/buhkz.png"
}

add_to_apps_screen = [
	{
		"name": "kz_accounting",
		"logo": "/assets/kz_accounting/images/buh_logo.svg",
		"title": "KZ Accounting",
		"route": "/app/kz-accounting"
	}
]
#app_include_js = "/assets/almatyhealthcare/js/almatyhealthcare.js"
app_include_js = [
    "/assets/kz_accounting/js/pwa_init.js",
]




# Apps
# ------------------


# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "kz_accounting",
# 		"logo": "/assets/kz_accounting/logo.png",
# 		"title": "KZ Accounting",
# 		"route": "/kz_accounting",
# 		"has_permission": "kz_accounting.api.permission.has_app_permission",
# 	}
# ]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `kz_accounting/dock/kz_accounting/kz_accounting.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/kz_accounting/css/kz_accounting.css"
# app_include_js = "/assets/kz_accounting/js/kz_accounting.js"

# include js, css files in header of web template
# web_include_css = "/assets/kz_accounting/css/kz_accounting.css"
# web_include_js = "/assets/kz_accounting/js/kz_accounting.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "kz_accounting/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "kz_accounting/public/icons.svg"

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

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "kz_accounting.utils.jinja_methods",
# 	"filters": "kz_accounting.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "kz_accounting.install.before_install"
# after_install = "kz_accounting.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "kz_accounting.uninstall.before_uninstall"
# after_uninstall = "kz_accounting.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "kz_accounting.utils.before_app_install"
# after_app_install = "kz_accounting.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "kz_accounting.utils.before_app_uninstall"
# after_app_uninstall = "kz_accounting.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "kz_accounting.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "kz_accounting.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "kz_accounting.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["kz_accounting.search.awesomebar_results"]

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
# 		"kz_accounting.tasks.all"
# 	],
# 	"daily": [
# 		"kz_accounting.tasks.daily"
# 	],
# 	"hourly": [
# 		"kz_accounting.tasks.hourly"
# 	],
# 	"weekly": [
# 		"kz_accounting.tasks.weekly"
# 	],
# 	"monthly": [
# 		"kz_accounting.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "kz_accounting.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "kz_accounting.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "kz_accounting.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "kz_accounting.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["kz_accounting.utils.before_request"]
# after_request = ["kz_accounting.utils.after_request"]

# Job Events
# ----------
# before_job = ["kz_accounting.utils.before_job"]
# after_job = ["kz_accounting.utils.after_job"]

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
# 	"kz_accounting.auth.validate"
# ]

# on_social_login = "kz_accounting.auth.on_social_login"

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


standard_chart_of_accounts = {
	"Kazakhstan": [
		"kz_accounting/kzaccount/kz_chart_of_accounts.json"
	]
}

after_install = [
    "kz_accounting.setup.custom_fields.setup_kz_custom_fields",
    "kz_accounting.setup.setup_defaults.setup_kz_defaults",
    "kz_accounting.print_format.setup_print_formats.setup_kz_print_formats",
    "kz_accounting.payroll_kz.setup_payroll.setup_kz_payroll_components",
    "kz_accounting.fno.setup_fno.setup_kz_tax_declaration",
    "kz_accounting.fno.setup_fno.setup_kz_fno_client_script",
    "kz_accounting.esf.setup_esf.setup_kz_esf_client_script",
    "kz_accounting.setup.setup_defaults.setup_kz_workspace"
]

after_migrate = [
    "kz_accounting.setup.custom_fields.setup_kz_custom_fields",
    "kz_accounting.setup.setup_defaults.setup_kz_defaults",
    "kz_accounting.print_format.setup_print_formats.setup_kz_print_formats",
    "kz_accounting.payroll_kz.setup_payroll.setup_kz_payroll_components",
    "kz_accounting.fno.setup_fno.setup_kz_tax_declaration",
    "kz_accounting.fno.setup_fno.setup_kz_fno_client_script",
    "kz_accounting.esf.setup_esf.setup_kz_esf_client_script",
    "kz_accounting.setup.setup_defaults.setup_kz_workspace"
]


#doc_events = {
#    "Sales Invoice": {
#        "on_submit": "kz_accounting.utils.medical_bridge.on_sales_invoice_submit"
#    }
#}
doctype_list_js = {
    "Sales Invoice": "public/js/sales_invoice_list.js"
}
doctype_js = {
    "KZ Tax Declaration": "public/js/kz_tax_declaration.js"
}

web_include_js = ["/assets/kz_accounting/js/pwa_init.js"]
