import frappe

@frappe.whitelist()
def copy_child(doctype,doc):
    doc_1 = frappe.get_doc(doctype,doc)
    copy = frappe.copy_doc(doc_1)
    copy.insert()
    return copy.name


@frappe.whitelist()
def get_carton_list(item):
    frappe.db.sql('''select parent from `tabCarton Item` where item =%s ''',(item))
    