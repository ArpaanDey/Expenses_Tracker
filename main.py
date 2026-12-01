import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from database import (
    initialize_database,
    add_transaction,
    get_transactions,
    get_summary,
    delete_transaction
)

# ---------------- COLORS ----------------
BG = "#F4F6FA"
SIDEBAR = "#172554"
PRIMARY = "#3457D5"
WHITE = "#FFFFFF"
TEXT = "#172033"
MUTED = "#718096"
GREEN = "#16A34A"
RED = "#DC2626"


class ExpenseTrackerApp:

    def __init__(self, root):
        self.root = root
        self.root.title("ExpenseFlow - Personal Finance")
        self.root.geometry("1200x750")
        self.root.minsize(1000, 650)
        self.root.configure(bg=BG)

        initialize_database()
        self.setup_style()
        self.build_ui()
        self.refresh_data()

    # ---------------- STYLE ----------------
    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=WHITE,
            foreground=TEXT,
            rowheight=35,
            fieldbackground=WHITE,
            font=("Arial", 10),
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#EAF0FA",
            foreground=SIDEBAR,
            font=("Arial", 10, "bold"),
            relief="flat"
        )

        style.map(
            "Treeview",
            background=[("selected", "#DBEAFE")],
            foreground=[("selected", TEXT)]
        )

        style.configure(
            "TCombobox",
            padding=8,
            fieldbackground=WHITE
        )

    # ---------------- MAIN UI ----------------
    def build_ui(self):

        main = tk.Frame(self.root, bg=BG)
        main.pack(fill="both", expand=True)

        # SIDEBAR
        sidebar = tk.Frame(main, bg=SIDEBAR, width=225)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="◆  ExpenseFlow",
            bg=SIDEBAR,
            fg=WHITE,
            font=("Arial", 19, "bold")
        ).pack(anchor="w", padx=22, pady=(35, 45))

        self.sidebar_item(sidebar, "▣   Dashboard", True)
        self.sidebar_item(sidebar, "＋   Transactions")
        self.sidebar_item(sidebar, "◷   Reports")

        tk.Label(
            sidebar,
            text="PERSONAL FINANCE",
            bg=SIDEBAR,
            fg="#94A3B8",
            font=("Arial", 9, "bold")
        ).pack(anchor="w", padx=22, pady=(45, 12))

        tk.Label(
            sidebar,
            text="Manage your money\nwith confidence.",
            bg=SIDEBAR,
            fg="#CBD5E1",
            font=("Arial", 10),
            justify="left"
        ).pack(anchor="w", padx=22)

        # CONTENT AREA
        content = tk.Frame(main, bg=BG)
        content.pack(side="left", fill="both", expand=True)

        # TOP HEADER
        header = tk.Frame(content, bg=WHITE, height=80)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Dashboard",
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 21, "bold")
        ).pack(side="left", padx=28)

        tk.Label(
            header,
            text="PERSONAL EXPENSE TRACKER",
            bg=WHITE,
            fg=MUTED,
            font=("Arial", 9, "bold")
        ).pack(side="right", padx=28)

        # DASHBOARD BODY
        body = tk.Frame(content, bg=BG)
        body.pack(fill="both", expand=True, padx=25, pady=22)

        tk.Label(
            body,
            text="Welcome back!",
            bg=BG,
            fg=TEXT,
            font=("Arial", 19, "bold")
        ).pack(anchor="w")

        tk.Label(
            body,
            text="Here is your financial overview.",
            bg=BG,
            fg=MUTED,
            font=("Arial", 10)
        ).pack(anchor="w", pady=(4, 18))

        # SUMMARY CARDS
        cards = tk.Frame(body, bg=BG)
        cards.pack(fill="x", pady=(0, 22))

        self.income_label = self.create_card(
            cards, "TOTAL INCOME", "₹0.00", GREEN
        )

        self.expense_label = self.create_card(
            cards, "TOTAL EXPENSES", "₹0.00", RED
        )

        self.balance_label = self.create_card(
            cards, "AVAILABLE BALANCE", "₹0.00", PRIMARY
        )

        # LOWER SECTION
        lower = tk.Frame(body, bg=BG)
        lower.pack(fill="both", expand=True)

        # TRANSACTION FORM
        form = tk.Frame(
            lower,
            bg=WHITE,
            padx=18,
            pady=18,
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )
        form.pack(side="left", fill="y", padx=(0, 15))

        tk.Label(
            form,
            text="Add Transaction",
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 15, "bold")
        ).pack(anchor="w", pady=(0, 18))

        self.type_var = tk.StringVar(value="Expense")
        self.category_var = tk.StringVar(value="Food")
        self.amount_var = tk.StringVar()
        self.date_var = tk.StringVar(value=date.today().isoformat())
        self.description_var = tk.StringVar()

        self.field_label(form, "Transaction Type")

        ttk.Combobox(
            form,
            textvariable=self.type_var,
            values=["Income", "Expense"],
            state="readonly",
            width=25
        ).pack(fill="x", pady=(5, 14))

        self.field_label(form, "Category")

        ttk.Combobox(
            form,
            textvariable=self.category_var,
            values=[
                "Food", "Travel", "Shopping", "Bills",
                "Education", "Health", "Salary",
                "Freelance", "Other"
            ],
            width=25
        ).pack(fill="x", pady=(5, 14))

        self.field_label(form, "Amount (₹)")

        self.create_entry(form, self.amount_var)

        self.field_label(form, "Date (YYYY-MM-DD)")

        self.create_entry(form, self.date_var)

        self.field_label(form, "Description")

        self.create_entry(form, self.description_var)

        tk.Button(
            form,
            text="+  Add Transaction",
            command=self.handle_add,
            bg=PRIMARY,
            fg=WHITE,
            activebackground="#2444B5",
            activeforeground=WHITE,
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            pady=11
        ).pack(fill="x", pady=(18, 0))

        # TRANSACTION HISTORY
        history = tk.Frame(
            lower,
            bg=WHITE,
            padx=17,
            pady=17,
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )
        history.pack(side="left", fill="both", expand=True)

        top = tk.Frame(history, bg=WHITE)
        top.pack(fill="x", pady=(0, 15))

        tk.Label(
            top,
            text="Recent Transactions",
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 15, "bold")
        ).pack(side="left")

        tk.Button(
            top,
            text="Refresh",
            command=self.refresh_data,
            bg="#EAF0FA",
            fg=PRIMARY,
            relief="flat",
            padx=12,
            pady=6,
            cursor="hand2"
        ).pack(side="right")

        columns = (
            "id", "type", "category",
            "amount", "date", "description"
        )

        self.tree = ttk.Treeview(
            history,
            columns=columns,
            show="headings"
        )

        headings = {
            "id": "ID",
            "type": "TYPE",
            "category": "CATEGORY",
            "amount": "AMOUNT (₹)",
            "date": "DATE",
            "description": "DESCRIPTION"
        }

        widths = {
            "id": 40,
            "type": 80,
            "category": 95,
            "amount": 105,
            "date": 100,
            "description": 130
        }

        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(
                col,
                width=widths[col],
                anchor="center"
            )

        self.tree.column("description", anchor="w")

        self.tree.pack(fill="both", expand=True)

        tk.Button(
            history,
            text="Delete Selected Transaction",
            command=self.handle_delete,
            bg="#FEE2E2",
            fg=RED,
            relief="flat",
            font=("Arial", 9, "bold"),
            padx=12,
            pady=9,
            cursor="hand2"
        ).pack(anchor="w", pady=(13, 0))

    # ---------------- COMPONENTS ----------------
    def sidebar_item(self, parent, text, active=False):
        bg = "#29427D" if active else SIDEBAR

        tk.Label(
            parent,
            text=text,
            bg=bg,
            fg=WHITE if active else "#CBD5E1",
            font=("Arial", 11, "bold" if active else "normal"),
            padx=20,
            pady=13,
            anchor="w"
        ).pack(fill="x", padx=10, pady=3)

    def create_card(self, parent, title, value, color):
        card = tk.Frame(
            parent,
            bg=WHITE,
            padx=18,
            pady=17,
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )

        card.pack(side="left", fill="x", expand=True, padx=(0, 12))

        tk.Label(
            card,
            text=title,
            bg=WHITE,
            fg=MUTED,
            font=("Arial", 9, "bold")
        ).pack(anchor="w")

        label = tk.Label(
            card,
            text=value,
            bg=WHITE,
            fg=color,
            font=("Arial", 21, "bold")
        )

        label.pack(anchor="w", pady=(9, 0))
        return label

    def field_label(self, parent, text):
        tk.Label(
            parent,
            text=text,
            bg=WHITE,
            fg="#475569",
            font=("Arial", 9, "bold")
        ).pack(anchor="w", pady=(2, 0))

    def create_entry(self, parent, variable):
        entry = tk.Entry(
            parent,
            textvariable=variable,
            bg="#F8FAFC",
            fg=TEXT,
            relief="flat",
            highlightbackground="#CBD5E1",
            highlightthickness=1,
            font=("Arial", 10)
        )

        entry.pack(fill="x", ipady=9, pady=(5, 14))

    # ---------------- ADD TRANSACTION ----------------
    def handle_add(self):
        transaction_type = self.type_var.get()
        category = self.category_var.get().strip()
        description = self.description_var.get().strip()
        date_text = self.date_var.get().strip()

        try:
            amount = float(self.amount_var.get())

            if amount <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Amount",
                "Enter an amount greater than zero."
            )
            return

        try:
            date.fromisoformat(date_text)

        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Use YYYY-MM-DD format."
            )
            return

        if not category:
            messagebox.showerror(
                "Missing Category",
                "Please select a category."
            )
            return

        add_transaction(
            transaction_type,
            category,
            amount,
            date_text,
            description
        )

        messagebox.showinfo(
            "Success",
            "Transaction added successfully!"
        )

        self.amount_var.set("")
        self.description_var.set("")
        self.refresh_data()

    # ---------------- DELETE TRANSACTION ----------------
    def handle_delete(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Select a transaction first."
            )
            return

        transaction_id = self.tree.item(
            selected[0], "values"
        )[0]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this transaction?"
        )

        if confirm:
            delete_transaction(int(transaction_id))
            self.refresh_data()

    # ---------------- REFRESH DATA ----------------
    def refresh_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        records = get_transactions()

        for row in records:
            self.tree.insert(
                "",
                "end",
                values=(
                    row["id"],
                    row["type"],
                    row["category"],
                    f'{row["amount"]:.2f}',
                    row["date"],
                    row["description"]
                )
            )

        summary = get_summary()

        self.income_label.config(
            text=f'₹{summary["income"]:,.2f}'
        )

        self.expense_label.config(
            text=f'₹{summary["expense"]:,.2f}'
        )

        self.balance_label.config(
            text=f'₹{summary["balance"]:,.2f}'
        )


# ---------------- RUN APPLICATION ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()
