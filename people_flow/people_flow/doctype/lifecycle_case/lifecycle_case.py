# Copyright (c) 2026, Ansh Shah and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import add_days, today


class LifecycleCase(Document):
	def validate(self):
		self.populare_tasks_from_template()
		self.update_task_dates_and_completion()
		self.validate_mandatory_tasks_before_closing()

	def populare_tasks_from_template(self):
		if not self.template or self.tasks:
			return
		template = frappe.get_doc("Lifecycle Template", self.template)
		for row in template.tasks:
			due_date = add_days(self.joiningexit_date, row.due_offset_days)
			self.append("tasks", {
				"task_title": row.task_title,
				"department": row.department,
				"assigned_role": row.assigned_role,
				"due_date": due_date,
				"mandatory": row.mandatory,
				"status": "Open",
			})

	def update_task_dates_and_completion(self):
		completed_count = 0
		for row in self.tasks:
			if row.status == "Completed":
				if not row.completed_on:
					row.completed_on = today()
				completed_count += 1
			else:
				row.completed_on = None
		total_tasks = len(self.tasks)
		if total_tasks > 0:
			self.completion = (completed_count / total_tasks) * 100
			if self.completion == 100:
				self.status = "Completed"
		else:
			self.completion = 0

	def validate_mandatory_tasks_before_closing(self):
		if self.status != "Completed":
			return
		pending = [
			row.task_title
			for row in self.tasks
			if row.mandatory and row.status != "Completed"
		]
		if pending:
			frappe.throw(
				"Cannot complete this case. Finish these mandatory tasks first: " + ", ".join(pending)
			)