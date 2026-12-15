import frappe


def execute():
	# the old nhance fixture overwrote India Compliance fields (e.g. Place of Supply fetched a bare state number)
	if "india_compliance" not in frappe.get_installed_apps():
		return

	from india_compliance.gst_india.setup import create_custom_fields

	create_custom_fields()
