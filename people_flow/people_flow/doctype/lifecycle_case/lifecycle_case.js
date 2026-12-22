frappe.ui.form.on("Lifecycle Case", {
    // Runs every time the form opens or refreshes
    refresh(frm) {
        // 1. Filter the Template dropdown based on Type and Is Active
        frm.set_query("template", () => {
            return {
                filters: {
                    type: frm.doc.type,
                    is_active: 1,
                },
            };
        });

        // 2. Add a custom button (only if the case is saved and not already Completed)
        if (!frm.is_new() && frm.doc.status !== "Completed") {
            frm.add_custom_button("Mark All Tasks Completed", () => {
                (frm.doc.tasks || []).forEach((row) => {
                    row.status = "Completed";
                });
                frm.refresh_field("tasks");
                frm.dirty();
            });
        }
    },

    // Runs whenever the user changes the Type dropdown
    type(frm) {
        // Clear the selected template so you don't accidentally keep an Onboarding template on an Offboarding case
        frm.set_value("template", "");
    },
});