import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import csv
import os
from collections import defaultdict

import matplotlib.pyplot as plt


# ============================================================
# CONFIGURATION
# ============================================================

APP_TITLE = "Personal Finance Tracker"
DATA_FOLDER = "data"
DATA_FILE = os.path.join(DATA_FOLDER, "transactions.csv")

CATEGORIES = [
    "Food",
    "Transport",
    "Shopping",
    "Bills",
    "Entertainment",
    "Education",
    "Health",
    "Travel",
    "Rent",
    "Salary",
    "Freelance",
    "Investment",
    "Other"
]

CSV_HEADERS = [
    "id",
    "date",
    "type",
    "category",
    "description",
    "amount"
]


# ============================================================
# DATA MANAGEMENT
# ============================================================

def ensure_data_folder():
    """Create the data folder and CSV file if they don't exist."""

    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)

    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_HEADERS)
            writer.writeheader()


def load_transactions():
    """Load all transactions from CSV."""

    ensure_data_folder()

    transactions = []

    try:
        with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                transactions.append(row)

    except FileNotFoundError:
        pass

    return transactions


def save_transactions(transactions):
    """Save transactions to CSV."""

    ensure_data_folder()

    with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_HEADERS)
        writer.writeheader()
        writer.writerows(transactions)


def generate_id(transactions):
    """Generate a unique transaction ID."""

    if not transactions:
        return "1"

    ids = []

    for transaction in transactions:
        try:
            ids.append(int(transaction["id"]))
        except (ValueError, KeyError):
            pass

    return str(max(ids, default=0) + 1)


# ============================================================
# MAIN APPLICATION
# ============================================================

class FinanceTracker:

    def __init__(self, root):

        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("1200x750")
        self.root.minsize(1000, 650)

        self.transactions = load_transactions()

        self.setup_style()
        self.create_header()
        self.create_dashboard()
        self.create_input_section()
        self.create_transaction_table()

        self.refresh_all()

    # ========================================================
    # STYLE
    # ========================================================

    def setup_style(self):

        style = ttk.Style()

        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "Treeview",
            rowheight=30,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold")
        )

        style.configure(
            "TButton",
            font=("Arial", 10),
            padding=6
        )

        style.configure(
            "TLabel",
            font=("Arial", 10)
        )

    # ========================================================
    # HEADER
    # ========================================================

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#1f2937",
            height=70
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        title = tk.Label(
            header,
            text="💰 Personal Finance Tracker",
            font=("Arial", 22, "bold"),
            fg="white",
            bg="#1f2937"
        )

        title.pack(side="left", padx=25, pady=15)

        subtitle = tk.Label(
            header,
            text="Track • Analyze • Save",
            font=("Arial", 11),
            fg="#d1d5db",
            bg="#1f2937"
        )

        subtitle.pack(side="right", padx=25)

    # ========================================================
    # DASHBOARD
    # ========================================================

    def create_dashboard(self):

        dashboard = tk.Frame(self.root)
        dashboard.pack(fill="x", padx=20, pady=15)

        self.income_card = self.create_card(
            dashboard,
            "Total Income",
            "₹0.00"
        )

        self.expense_card = self.create_card(
            dashboard,
            "Total Expenses",
            "₹0.00"
        )

        self.savings_card = self.create_card(
            dashboard,
            "Savings",
            "₹0.00"
        )

        self.transaction_card = self.create_card(
            dashboard,
            "Transactions",
            "0"
        )

        self.income_card.pack(
            side="left",
            expand=True,
            fill="both",
            padx=5
        )

        self.expense_card.pack(
            side="left",
            expand=True,
            fill="both",
            padx=5
        )

        self.savings_card.pack(
            side="left",
            expand=True,
            fill="both",
            padx=5
        )

        self.transaction_card.pack(
            side="left",
            expand=True,
            fill="both",
            padx=5
        )

    def create_card(self, parent, title, value):

        card = tk.Frame(
            parent,
            bg="#f3f4f6",
            bd=1,
            relief="solid"
        )

        title_label = tk.Label(
            card,
            text=title,
            font=("Arial", 10),
            bg="#f3f4f6",
            fg="#6b7280"
        )

        title_label.pack(
            pady=(12, 2)
        )

        value_label = tk.Label(
            card,
            text=value,
            font=("Arial", 18, "bold"),
            bg="#f3f4f6",
            fg="#111827"
        )

        value_label.pack(
            pady=(2, 12)
        )

        card.value_label = value_label

        return card

    # ========================================================
    # INPUT SECTION
    # ========================================================

    def create_input_section(self):

        container = tk.LabelFrame(
            self.root,
            text="Add Transaction",
            font=("Arial", 11, "bold"),
            padx=10,
            pady=10
        )

        container.pack(
            fill="x",
            padx=20,
            pady=5
        )

        # Date
        tk.Label(
            container,
            text="Date"
        ).grid(
            row=0,
            column=0,
            padx=5,
            pady=5
        )

        self.date_entry = ttk.Entry(
            container,
            width=13
        )

        self.date_entry.insert(
            0,
            datetime.now().strftime("%Y-%m-%d")
        )

        self.date_entry.grid(
            row=1,
            column=0,
            padx=5
        )

        # Type
        tk.Label(
            container,
            text="Type"
        ).grid(
            row=0,
            column=1,
            padx=5
        )

        self.type_combo = ttk.Combobox(
            container,
            values=["Income", "Expense"],
            state="readonly",
            width=12
        )

        self.type_combo.set("Expense")

        self.type_combo.grid(
            row=1,
            column=1,
            padx=5
        )

        # Category
        tk.Label(
            container,
            text="Category"
        ).grid(
            row=0,
            column=2,
            padx=5
        )

        self.category_combo = ttk.Combobox(
            container,
            values=CATEGORIES,
            width=16
        )

        self.category_combo.set("Food")

        self.category_combo.grid(
            row=1,
            column=2,
            padx=5
        )

        # Description
        tk.Label(
            container,
            text="Description"
        ).grid(
            row=0,
            column=3,
            padx=5
        )

        self.description_entry = ttk.Entry(
            container,
            width=25
        )

        self.description_entry.grid(
            row=1,
            column=3,
            padx=5
        )

        # Amount
        tk.Label(
            container,
            text="Amount (₹)"
        ).grid(
            row=0,
            column=4,
            padx=5
        )

        self.amount_entry = ttk.Entry(
            container,
            width=15
        )

        self.amount_entry.grid(
            row=1,
            column=4,
            padx=5
        )

        # Add button
        add_button = ttk.Button(
            container,
            text="Add Transaction",
            command=self.add_transaction
        )

        add_button.grid(
            row=1,
            column=5,
            padx=10
        )

        # Delete button
        delete_button = ttk.Button(
            container,
            text="Delete Selected",
            command=self.delete_transaction
        )

        delete_button.grid(
            row=1,
            column=6,
            padx=5
        )

        # Charts
        charts_button = ttk.Button(
            container,
            text="View Charts",
            command=self.show_charts
        )

        charts_button.grid(
            row=1,
            column=7,
            padx=5
        )

        # CSV
        export_button = ttk.Button(
            container,
            text="Export CSV",
            command=self.export_csv
        )

        export_button.grid(
            row=1,
            column=8,
            padx=5
        )

        import_button = ttk.Button(
            container,
            text="Import CSV",
            command=self.import_csv
        )

        import_button.grid(
            row=1,
            column=9,
            padx=5
        )

    # ========================================================
    # TRANSACTION TABLE
    # ========================================================

    def create_transaction_table(self):

        frame = tk.Frame(self.root)
        frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        columns = (
            "id",
            "date",
            "type",
            "category",
            "description",
            "amount"
        )

        self.tree = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "id": "ID",
            "date": "Date",
            "type": "Type",
            "category": "Category",
            "description": "Description",
            "amount": "Amount"
        }

        widths = {
            "id": 50,
            "date": 120,
            "type": 100,
            "category": 130,
            "description": 300,
            "amount": 130
        }

        for column in columns:

            self.tree.heading(
                column,
                text=headings[column]
            )

            self.tree.column(
                column,
                width=widths[column],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

    # ========================================================
    # ADD TRANSACTION
    # ========================================================

    def add_transaction(self):

        date = self.date_entry.get().strip()
        transaction_type = self.type_combo.get()
        category = self.category_combo.get().strip()
        description = self.description_entry.get().strip()
        amount = self.amount_entry.get().strip()

        # Validate date
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Please enter date in YYYY-MM-DD format."
            )
            return

        # Validate amount
        try:
            amount_value = float(amount)

            if amount_value <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Amount",
                "Please enter a valid positive amount."
            )
            return

        if not category:
            messagebox.showerror(
                "Missing Category",
                "Please enter a category."
            )
            return

        if not description:
            description = "No description"

        transaction = {
            "id": generate_id(self.transactions),
            "date": date,
            "type": transaction_type,
            "category": category,
            "description": description,
            "amount": f"{amount_value:.2f}"
        }

        self.transactions.append(transaction)

        save_transactions(self.transactions)

        self.clear_inputs()
        self.refresh_all()

        messagebox.showinfo(
            "Success",
            "Transaction added successfully."
        )

    # ========================================================
    # DELETE TRANSACTION
    # ========================================================

    def delete_transaction(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a transaction to delete."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this transaction?"
        )

        if not confirm:
            return

        item = self.tree.item(selected[0])

        transaction_id = item["values"][0]

        self.transactions = [
            transaction
            for transaction in self.transactions
            if transaction["id"] != str(transaction_id)
        ]

        save_transactions(self.transactions)

        self.refresh_all()

    # ========================================================
    # CLEAR INPUTS
    # ========================================================

    def clear_inputs(self):

        self.description_entry.delete(
            0,
            tk.END
        )

        self.amount_entry.delete(
            0,
            tk.END
        )

        self.date_entry.delete(
            0,
            tk.END
        )

        self.date_entry.insert(
            0,
            datetime.now().strftime("%Y-%m-%d")
        )

    # ========================================================
    # CALCULATIONS
    # ========================================================

    def calculate_totals(self):

        total_income = 0
        total_expense = 0

        for transaction in self.transactions:

            amount = float(transaction["amount"])

            if transaction["type"] == "Income":
                total_income += amount

            elif transaction["type"] == "Expense":
                total_expense += amount

        savings = total_income - total_expense

        return total_income, total_expense, savings

    # ========================================================
    # MONTHLY TOTALS
    # ========================================================

    def calculate_monthly_totals(self):

        monthly = defaultdict(
            lambda: {
                "income": 0,
                "expense": 0
            }
        )

        for transaction in self.transactions:

            month = transaction["date"][:7]
            amount = float(transaction["amount"])

            if transaction["type"] == "Income":
                monthly[month]["income"] += amount

            else:
                monthly[month]["expense"] += amount

        return monthly

    # ========================================================
    # REFRESH
    # ========================================================

    def refresh_all(self):

        self.refresh_dashboard()
        self.refresh_table()

    def refresh_dashboard(self):

        income, expense, savings = self.calculate_totals()

        self.income_card.value_label.config(
            text=f"₹{income:,.2f}"
        )

        self.expense_card.value_label.config(
            text=f"₹{expense:,.2f}"
        )

        self.savings_card.value_label.config(
            text=f"₹{savings:,.2f}"
        )

        self.transaction_card.value_label.config(
            text=str(len(self.transactions))
        )

    def refresh_table(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        sorted_transactions = sorted(
            self.transactions,
            key=lambda x: x["date"],
            reverse=True
        )

        for transaction in sorted_transactions:

            self.tree.insert(
                "",
                "end",
                values=(
                    transaction["id"],
                    transaction["date"],
                    transaction["type"],
                    transaction["category"],
                    transaction["description"],
                    f"₹{float(transaction['amount']):,.2f}"
                )
            )

    # ========================================================
    # CATEGORY ANALYSIS
    # ========================================================

    def get_category_totals(self):

        category_totals = defaultdict(float)

        for transaction in self.transactions:

            if transaction["type"] == "Expense":

                category = transaction["category"]
                amount = float(transaction["amount"])

                category_totals[category] += amount

        return dict(category_totals)

    # ========================================================
    # CHARTS
    # ========================================================

    def show_charts(self):

        if not self.transactions:

            messagebox.showwarning(
                "No Data",
                "Add some transactions before viewing charts."
            )

            return

        self.show_category_chart()
        self.show_monthly_chart()

    def show_category_chart(self):

        category_totals = self.get_category_totals()

        if not category_totals:
            messagebox.showwarning(
                "No Expense Data",
                "Add some expenses to view category analysis."
            )
            return

        categories = list(category_totals.keys())
        amounts = list(category_totals.values())

        plt.figure(
            figsize=(9, 6)
        )

        plt.bar(
            categories,
            amounts
        )

        plt.title(
            "Expenses by Category"
        )

        plt.xlabel(
            "Category"
        )

        plt.ylabel(
            "Amount (₹)"
        )

        plt.xticks(
            rotation=35,
            ha="right"
        )

        plt.tight_layout()

        plt.show()

    def show_monthly_chart(self):

        monthly = self.calculate_monthly_totals()

        if not monthly:
            return

        months = sorted(monthly.keys())

        income = [
            monthly[month]["income"]
            for month in months
        ]

        expenses = [
            monthly[month]["expense"]
            for month in months
        ]

        x = range(len(months))

        width = 0.35

        plt.figure(
            figsize=(10, 6)
        )

        income_positions = [
            value - width / 2
            for value in x
        ]

        expense_positions = [
            value + width / 2
            for value in x
        ]

        plt.bar(
            income_positions,
            income,
            width=width,
            label="Income"
        )

        plt.bar(
            expense_positions,
            expenses,
            width=width,
            label="Expenses"
        )

        plt.xticks(
            list(x),
            months
        )

        plt.title(
            "Monthly Income vs Expenses"
        )

        plt.xlabel(
            "Month"
        )

        plt.ylabel(
            "Amount (₹)"
        )

        plt.legend()

        plt.tight_layout()

        plt.show()

    # ========================================================
    # CSV EXPORT
    # ========================================================

    def export_csv(self):

        if not self.transactions:

            messagebox.showwarning(
                "No Data",
                "There are no transactions to export."
            )

            return

        file_path = filedialog.asksaveasfilename(
            title="Export Transactions",
            defaultextension=".csv",
            filetypes=[
                ("CSV files", "*.csv"),
                ("All files", "*.*")
            ]
        )

        if not file_path:
            return

        try:

            with open(
                file_path,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.DictWriter(
                    file,
                    fieldnames=CSV_HEADERS
                )

                writer.writeheader()
                writer.writerows(self.transactions)

            messagebox.showinfo(
                "Export Successful",
                f"CSV exported successfully:\n{file_path}"
            )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                str(error)
            )

    # ========================================================
    # CSV IMPORT
    # ========================================================

    def import_csv(self):

        file_path = filedialog.askopenfilename(
            title="Import Transactions",
            filetypes=[
                ("CSV files", "*.csv"),
                ("All files", "*.*")
            ]
        )

        if not file_path:
            return

        try:

            imported_transactions = []

            with open(
                file_path,
                "r",
                newline="",
                encoding="utf-8"
            ) as file:

                reader = csv.DictReader(file)

                required_fields = set(CSV_HEADERS)

                if not required_fields.issubset(
                    set(reader.fieldnames or [])
                ):

                    messagebox.showerror(
                        "Invalid CSV",
                        "The CSV file has an invalid format."
                    )

                    return

                for row in reader:

                    imported_transactions.append(
                        {
                            "id": row["id"],
                            "date": row["date"],
                            "type": row["type"],
                            "category": row["category"],
                            "description": row["description"],
                            "amount": row["amount"]
                        }
                    )

            if not imported_transactions:

                messagebox.showwarning(
                    "Empty CSV",
                    "The selected CSV contains no transactions."
                )

                return

            choice = messagebox.askyesno(
                "Import Transactions",
                "Do you want to replace your current transactions?\n\n"
                "Yes = Replace\n"
                "No = Add to existing transactions"
            )

            if choice:

                self.transactions = imported_transactions

            else:

                for transaction in imported_transactions:

                    transaction["id"] = generate_id(
                        self.transactions
                    )

                    self.transactions.append(
                        transaction
                    )

            save_transactions(self.transactions)

            self.refresh_all()

            messagebox.showinfo(
                "Import Successful",
                "Transactions imported successfully."
            )

        except Exception as error:

            messagebox.showerror(
                "Import Error",
                str(error)
            )


# ============================================================
# APPLICATION START
# ============================================================

def main():

    ensure_data_folder()

    root = tk.Tk()

    app = FinanceTracker(root)

    root.mainloop()


if __name__ == "__main__":
    main()