"""Frappe's own code decides what a message page says; message.html shows it in the Abenext style."""

from frappe.www import message as frappe_message

no_cache = 1


def get_context(context):
	return frappe_message.get_context(context)
