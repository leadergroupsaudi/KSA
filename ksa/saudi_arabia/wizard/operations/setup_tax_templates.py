import json
import os

import frappe
from erpnext.setup.setup_wizard.operations.taxes_setup import from_detailed_data, simple_to_detailed

def setup_templates(doc,method=None):
	if doc.country == 'Saudi Arabia' and doc.flags.get("ksa_new_company"):
		# Runs on Company on_update; the chart of accounts is created in the same
		# event by ERPNext, so skip until the root accounts exist.
		if not frappe.db.exists("Account", {"company": doc.name, "is_group": 1, "parent_account": ("is", "not set")}):
			return

		file_path = os.path.join(os.path.dirname(__file__), "..", "data", "ksa_template.json")
		with open(file_path, "r") as json_file:
			simple_template = json.load(json_file)

		# on_update fires on every save, skip if templates were already created
		if frappe.db.exists("Item Tax Template", {"company": doc.name, "title": ("in", list(simple_template))}):
			return

		template = simple_to_detailed(simple_template)
		from_detailed_data(doc.name,template)
