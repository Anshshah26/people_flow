import frappe
from frappe.utils import today


def send_overdue_task_alerts():
	overdue_tasks = frappe.get_all(
		"Lifecycle Case Task",
		filters={
			"status": ["!=", "Completed"],
			"due_date": ["<", today()],
		},
		fields=["parent", "task_title", "department", "due_date", "assigned_role"],
	)
	if not overdue_tasks:
		return

	tasks_by_user = {}
	for t in overdue_tasks:
		users = []
		if t.assigned_role:
			users = frappe.get_all(
				"Has Role",
				filters={
					"role": t.assigned_role,
					"parenttype": "User",
				},
				pluck="parent",
			)
		if not users:
			users = ["Administrator"]
		for user in users:
			tasks_by_user.setdefault(user, []).append(t)

	for user, tasks in tasks_by_user.items():
		lines = [
			f"- <b>{t.parent}</b>: {t.task_title} ({t.department}) — Due: {t.due_date}"
			for t in tasks
		]
		message = "<br>".join(lines)

		frappe.get_doc({
			"doctype": "Notification Log",
			"subject": f"People Flow: {len(tasks)} Overdue Lifecycle Task(s)",
			"email_content": f"The following tasks are past their due date:<br><br>{message}",
			"for_user": user,
			"type": "Alert",
		}).insert(ignore_permissions=True)

		user_email = frappe.db.get_value("User", user, "email")
		if user_email:
			try:
				frappe.sendmail(
					recipients=[user_email],
					subject=f"People Flow: {len(tasks)} Overdue Lifecycle Task(s)",
					message=message,
					now=False,
					delayed=True,
				)
			except Exception as e:
				frappe.log_error(
					message=str(e),
					title=f"People Flow Email Alert Failed for {user}",
				)

	frappe.db.commit()