# People Flow

A custom **Frappe** application for managing employee lifecycle workflows (onboarding, offboarding, and internal transitions) with automated task tracking, custom handover checklists, and overdue task alerts.

---

## Features

- **Lifecycle Case Tracking:** Manage employee lifecycle processes using the `Lifecycle Case` DocType with sequential naming (`PF-.YYYY.-.#####`) and child task tables (`Lifecycle Case Task`).
- **Auto-Completion:** Automatically updates parent case progress and transitions the case status to **Completed** once all associated tasks are marked completed.
- **Custom Print Format:** Includes a custom HTML/CSS **Handover Checklist** print format for `Lifecycle Case` with a metadata grid, structured task table, and signature lines.
- **Automated Overdue Alerts:** Scheduled task (`people_flow.tasks.send_overdue_task_alerts`) that identifies overdue tasks, groups them by assigned role/user, and sends:
  - In-app **Notification Log** alerts in Frappe Desk.
  - Digest emails queued via `frappe.sendmail()` into Frappe's **Email Queue**.

---

## Key DocTypes

| DocType | Type | Description |
| :--- | :--- | :--- |
| **Lifecycle Case** | Parent | Tracks the overall employee lifecycle case, status, and task completion progress. |
| **Lifecycle Case Task** | Child Table | Tracks individual action items, departments, assigned roles, due dates, and completion status. |

---

## Installation

From your Frappe bench directory:

```bash
bench get-app [https://github.com/Anshshah26/people_flow.git](https://github.com/Anshshah26/people_flow.git)
bench --site <your-site> install-app people_flow
bench --site <your-site> migrate
