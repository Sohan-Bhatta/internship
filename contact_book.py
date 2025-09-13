import tkinter as tk
from tkinter import messagebox
import json
import os

CONTACTS_FILE = "contacts.json"

# ---------------- Storage ----------------
def load_contacts():
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as f:
            return json.load(f)
    return []

def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as f:
        json.dump(contacts, f, indent=4)

# ---------------- Contact Book App ----------------
class ContactBook:
    def __init__(self, root):
        self.root = root
        self.root.title("📒 Contact Book")
        self.root.geometry("600x400")

        # Contacts data
        self.contacts = load_contacts()

        # --- Left Panel (Form) ---
        form_frame = tk.Frame(self.root, padx=10, pady=10)
        form_frame.pack(side="left", fill="y")

        tk.Label(form_frame, text="Name:").grid(row=0, column=0, sticky="w")
        self.name_entry = tk.Entry(form_frame, width=25)
        self.name_entry.grid(row=0, column=1)

        tk.Label(form_frame, text="Phone:").grid(row=1, column=0, sticky="w")
        self.phone_entry = tk.Entry(form_frame, width=25)
        self.phone_entry.grid(row=1, column=1)

        tk.Label(form_frame, text="Email:").grid(row=2, column=0, sticky="w")
        self.email_entry = tk.Entry(form_frame, width=25)
        self.email_entry.grid(row=2, column=1)

        tk.Label(form_frame, text="Address:").grid(row=3, column=0, sticky="w")
        self.address_entry = tk.Entry(form_frame, width=25)
        self.address_entry.grid(row=3, column=1)

        # Buttons
        tk.Button(form_frame, text="Add Contact", command=self.add_contact, width=20, bg="lightgreen").grid(row=4, column=0, columnspan=2, pady=5)
        tk.Button(form_frame, text="Update Contact", command=self.update_contact, width=20, bg="lightblue").grid(row=5, column=0, columnspan=2, pady=5)
        tk.Button(form_frame, text="Delete Contact", command=self.delete_contact, width=20, bg="tomato").grid(row=6, column=0, columnspan=2, pady=5)

        # --- Right Panel (List & Search) ---
        right_frame = tk.Frame(self.root, padx=10, pady=10)
        right_frame.pack(side="right", fill="both", expand=True)

        tk.Label(right_frame, text="Search:").pack(anchor="w")
        self.search_entry = tk.Entry(right_frame, width=30)
        self.search_entry.pack(anchor="w", pady=5)
        tk.Button(right_frame, text="Search", command=self.search_contact).pack(anchor="w")

        self.listbox = tk.Listbox(right_frame, width=50, height=20)
        self.listbox.pack(fill="both", expand=True, pady=10)
        self.listbox.bind("<<ListboxSelect>>", self.load_selected_contact)

        # Load initial contacts
        self.show_contacts()

    # --- CRUD Methods ---
    def add_contact(self):
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        address = self.address_entry.get().strip()

        if not name or not phone:
            messagebox.showwarning("Input Error", "Name and Phone are required!")
            return

        self.contacts.append({"name": name, "phone": phone, "email": email, "address": address})
        save_contacts(self.contacts)
        self.show_contacts()
        self.clear_form()

    def update_contact(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Select Contact", "Please select a contact to update.")
            return

        index = selected[0]
        self.contacts[index] = {
            "name": self.name_entry.get().strip(),
            "phone": self.phone_entry.get().strip(),
            "email": self.email_entry.get().strip(),
            "address": self.address_entry.get().strip()
        }
        save_contacts(self.contacts)
        self.show_contacts()
        self.clear_form()

    def delete_contact(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Select Contact", "Please select a contact to delete.")
            return

        index = selected[0]
        del self.contacts[index]
        save_contacts(self.contacts)
        self.show_contacts()
        self.clear_form()

    def search_contact(self):
        query = self.search_entry.get().strip().lower()
        results = [c for c in self.contacts if query in c["name"].lower() or query in c["phone"]]
        self.show_contacts(results)

    # --- Helper Methods ---
    def show_contacts(self, contacts=None):
        self.listbox.delete(0, tk.END)
        if contacts is None:
            contacts = self.contacts
        for c in contacts:
            self.listbox.insert(tk.END, f"{c['name']} - {c['phone']}")

    def load_selected_contact(self, event):
        selected = self.listbox.curselection()
        if not selected:
            return
        index = selected[0]
        contact = self.contacts[index]
        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, contact["name"])
        self.phone_entry.delete(0, tk.END)
        self.phone_entry.insert(0, contact["phone"])
        self.email_entry.delete(0, tk.END)
        self.email_entry.insert(0, contact["email"])
        self.address_entry.delete(0, tk.END)
        self.address_entry.insert(0, contact["address"])

    def clear_form(self):
        self.name_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.address_entry.delete(0, tk.END)

# ---------------- Run App ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ContactBook(root)
    root.mainloop()
