import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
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
BUDGET_FILE = os.path.join(DATA_FOLDER, "budget.txt")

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


def load_budget():
    """Load the monthly budget from file."""

    ensure_data_folder()

    if not os.path.exists(BUDGET_FILE):
        return 0.0

    try:
        with open(BUDGET_FILE, "r", encoding="utf-8") as file:
            value = file.read().strip()

            if not value:
                return 0.0

            return float(value)

    except (ValueError, OSError):
        return 0.0


def save_budget(amount):
    """Save the monthly budget to file."""

    ensure_data_folder()

    with open(BUDGET_FILE, "w", encoding="utf-8") as file:
        file.write(str(amount))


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
        self.budget_value = load_budget()

        self.setup_style()
        self.create_header()
        self.create_dashboard()
        self.create_budget_section()
        self.create_input_section()
        self.create_filter_section()
        self.create_transaction_table()
        self.create_insights_section()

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
        card = ttk.Frame(parent, padding=15)

        title_label = ttk.Label(
            card,
            text=title,
            font=("Arial", 11)
    )
        title_label.pack()

        value_label = ttk.Label(
            card,
            text=value,
            font=("Arial", 20, "bold")
    )
        value_label.pack(pady=(5, 0))

        # Store labels inside the card
        card.title_label = title_label
        card.value_label = value_label

        return card
    
    # ========================================================
    # BUDGET SECTION
    # ========================================================

    def create_budget_section(self):

        container = tk.LabelFrame(
            self.root,
            text="Monthly Budget",
            font=("Arial", 11, "bold"),
            padx=10,
            pady=10
        )

        container.pack(
            fill="x",
            padx=20,
            pady=5
        )

        # Budget input
        tk.Label(
            container,
            text="Budget (₹)"
        ).grid(
            row=0,
            column=0,
            padx=5,
            pady=5
        )

        self.budget_entry = ttk.Entry(
            container,
            width=18
        )

        self.budget_entry.grid(
            row=0,
            column=1,
            padx=5
        )

        self.budget_entry.insert(
            0,
            str(self.budget_value)
        )

        # Set budget button
        budget_button = ttk.Button(
            container,
            text="Set Budget",
            command=self.set_budget
        )

        budget_button.grid(
            row=0,
            column=2,
            padx=10
        )

        # Current budget
        tk.Label(
            container,
            text="Budget:"
        ).grid(
            row=0,
            column=3,
            padx=5
        )

        self.budget_label = tk.Label(
            container,
            text=f"₹{self.budget_value:,.2f}",
            font=("Arial", 10, "bold")
        )

        self.budget_label.grid(
            row=0,
            column=4,
            padx=10
        )

        # Spent
        tk.Label(
            container,
            text="Spent:"
        ).grid(
            row=0,
            column=5,
            padx=5
        )

        self.spent_label = tk.Label(
            container,
            text="₹0.00",
            font=("Arial", 10, "bold")
        )

        self.spent_label.grid(
            row=0,
            column=6,
            padx=10
        )

        # Remaining
        tk.Label(
            container,
            text="Remaining:"
        ).grid(
            row=0,
            column=7,
            padx=5
        )

        self.remaining_label = tk.Label(
            container,
            text="₹0.00",
            font=("Arial", 10, "bold")
        )

        self.remaining_label.grid(
            row=0,
            column=8,
            padx=10
        )

        # Usage percentage
        tk.Label(
            container,
            text="Usage:"
        ).grid(
            row=0,
            column=9,
            padx=5
        )

        self.percentage_label = tk.Label(
            container,
            text="0.0%",
            font=("Arial", 10, "bold")
        )

        self.percentage_label.grid(
            row=0,
            column=10,
            padx=10
        )
        # Budget Progress Bar
        self.budget_progress = ttk.Progressbar(
            container,
            orient="horizontal",
            length=180,
            mode="determinate"
        )

        self.budget_progress.grid(
            row=1,
            column=0,
            columnspan=11,
            padx=10,
            pady=(10, 5),
            sticky="ew"
        )

    def set_budget(self):
        """Set or update the monthly budget."""

        budget = simpledialog.askfloat(        
            "Set Budget",
            "Enter your monthly budget:",
            minvalue=0
    )

        if budget is not None:
            self.budget_value = budget
            save_budget(budget)
            self.refresh_budget()
            messagebox.showinfo(
            "Budget Updated",
            f"Monthly budget set to ₹{budget:,.2f}"
        )    

    # ============================================================
    # FINANCIAL INSIGHTS
    # ============================================================

    def create_insights_section(self):
        self.insights_frame = ttk.LabelFrame(
        self.root,
        text="Financial Insights",
        padding=15
    )

        self.insights_frame.pack(
        fill="x",
        padx=20,
        pady=10,
        ipadx=10,
    )
        
    # Top Spending Category
        ttk.Label(
        self.insights_frame,
        text="Top Spending Category:"
    ).grid(
        row=0,
        column=0,
        padx=10,
        pady=8,
        sticky="w"
    )

        self.top_category_label = ttk.Label(
        self.insights_frame,
        text="No data"
    )

        self.top_category_label.grid(
        row=0,
        column=1,
        padx=10,
        pady=8,
        sticky="w"
    )

    # Top Category Amount
        ttk.Label(
        self.insights_frame,
        text="Amount Spent:"
    ).grid(
        row=0,
        column=2,
        padx=10,
        pady=8,
        sticky="w"
    )

        self.top_category_amount_label = ttk.Label(
        self.insights_frame,
        text="₹0.00"
    )

        self.top_category_amount_label.grid(
        row=0,
        column=3,
        padx=10,
        pady=8,
        sticky="w"
    )

    # Savings Rate
        ttk.Label(
        self.insights_frame,
        text="Savings Rate:"
    ).grid(
        row=1,
        column=0,
        padx=10,
        pady=8,
        sticky="w"
    )

        self.savings_rate_label = ttk.Label(
        self.insights_frame,
        text="0.00%"
    )

        self.savings_rate_label.grid(
        row=1,
        column=1,
        padx=10,
        pady=8,
        sticky="w"
    )

    # Average Expense
        ttk.Label(
        self.insights_frame,
        text="Average Expense:"
    ).grid(
        row=1,
        column=2,
        padx=10,
        pady=8,
        sticky="w"
    )

        self.average_expense_label = ttk.Label(
        self.insights_frame,
        text="₹0.00"
    )

        self.average_expense_label.grid(
        row=1,
        column=3,
        padx=10,
        pady=8,
        sticky="w"
    )

    # Expense Count
        ttk.Label(
        self.insights_frame,
        text="Number of Expenses:"
    ).grid(
        row=2,
        column=0,
        padx=10,
        pady=8,
        sticky="w"
    )

        self.expense_count_label = ttk.Label(
        self.insights_frame,
        text="0"
    )

        self.expense_count_label.grid(
        row=2,
        column=1,
        padx=10,
        pady=8,
        sticky="w"
    )    

        # Financial Health Score
        health_frame = ttk.LabelFrame(
            self.insights_frame,
            text="Financial Health",
            padding=15
        )
        health_frame.grid(
            row=3,
            column=0,
            columnspan=2,
            padx=10,
            pady=10,
            sticky="ew"
        )

        self.health_score_label = ttk.Label(
            health_frame,
            text="0/100",
            font=("Arial", 24, "bold")
        )
        self.health_score_label.pack(pady=(5, 2))

        self.health_status_label = ttk.Label(
            health_frame,
            text="Add transactions to calculate your score.",
            font=("Arial", 11, "bold")
        )
        self.health_status_label.pack(pady=2)

        self.health_message_label = ttk.Label(
            health_frame,
            text="",
            font=("Arial", 10),
            justify="left"
        )
        self.health_message_label.pack(pady=5)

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

    def create_filter_section(self):

     container = tk.LabelFrame(
        self.root,
        text="Search & Filter Transactions",
        font=("Arial", 11, "bold"),
        padx=10,
        pady=8
    )

     container.pack(
        fill="x",
        padx=20,
        pady=5
    )

    # Search
     tk.Label(
        container,
        text="Search"
    ).grid(
        row=0,
        column=0,
        padx=5
    )

     self.search_entry = ttk.Entry(
        container,
        width=22
    )

     self.search_entry.grid(
        row=0,
        column=1,
        padx=5
    )

    # Type filter
     tk.Label(
        container,
        text="Type"
    ).grid(
        row=0,
        column=2,
        padx=5
    )

     self.filter_type = ttk.Combobox(
        container,
        values=["All", "Income", "Expense"],
        state="readonly",
        width=12
    )

     self.filter_type.set("All")

     self.filter_type.grid(
        row=0,
        column=3,
        padx=5
    )

    # Category filter
     tk.Label(
        container,
        text="Category"
    ).grid(
        row=0,
        column=4,
        padx=5
    )

     self.filter_category = ttk.Combobox(
        container,
        values=["All"] + CATEGORIES,
        state="readonly",
        width=16
    )

     self.filter_category.set("All")

     self.filter_category.grid(
        row=0,
        column=5,
        padx=5
    )

    # Date filter
     tk.Label(
        container,
        text="Date"
    ).grid(
        row=0,
        column=6,
        padx=5
    )

     self.filter_date = ttk.Entry(
        container,
        width=13
    )

     self.filter_date.grid(
        row=0,
        column=7,
        padx=5
    )

    # Apply button
     apply_button = ttk.Button(
     container,
        text="Apply Filters",
        command=self.apply_filters
    )

     apply_button.grid(
        row=0,
        column=8,
        padx=5
    )

    # Clear button
     clear_button = ttk.Button(
        container,
        text="Clear Filters",
        command=self.clear_filters
    )

     clear_button.grid(
        row=0,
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
            show="headings",
            height=8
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
            fill="x",
            expand=False
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )


    # ========================================================
    # FILTER FUNCTIONS
    # ========================================================

    def apply_filters(self):

        search_text = self.search_entry.get().strip().lower()
        selected_type = self.filter_type.get()
        selected_category = self.filter_category.get()
        selected_date = self.filter_date.get().strip()

        filtered_transactions = []

        for transaction in self.transactions:

            # Search filter
            if search_text:
                searchable_text = (
                    transaction["description"] + " " +
                    transaction["category"]
                ).lower()

                if search_text not in searchable_text:
                    continue

            # Type filter
            if selected_type != "All":
                if transaction["type"] != selected_type:
                    continue

            # Category filter
            if selected_category != "All":
                if transaction["category"] != selected_category:
                    continue

            # Date filter
            if selected_date:
                if transaction["date"] != selected_date:
                    continue

            filtered_transactions.append(transaction)

        self.display_transactions(filtered_transactions)


    def clear_filters(self):

        self.search_entry.delete(0, tk.END)

        self.filter_type.set("All")

        self.filter_category.set("All")

        self.filter_date.delete(0, tk.END)

        self.refresh_table()


    def display_transactions(self, transactions):

        for item in self.tree.get_children():
            self.tree.delete(item)

        sorted_transactions = sorted(
            transactions,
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

        self.check_budget_warning()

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
    # SET BUDGET
    # ========================================================

    def set_budget(self):

        budget = self.budget_entry.get().strip()

        try:
            budget_value = float(budget)

            if budget_value <= 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Budget",
                "Please enter a valid positive budget amount."
            )

            return

        save_budget(budget_value)

        self.budget_value = budget_value

        self.budget_label.config(
            text=f"₹{budget_value:,.2f}"
        )

        messagebox.showinfo(
            "Budget Saved",
            "Monthly budget saved successfully."
        )    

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
    
    def calculate_insights(self):
         """Calculate financial insights from transactions."""

         if not self.transactions:
             return {
                "top_category": "No data",
                "top_category_amount": 0,
                "savings_rate": 0,
                "average_expense": 0,
                "expense_count": 0
             }

         total_income = 0.0
         total_expense = 0.0
         expense_count = 0
         category_totals = {}

         for transaction in self.transactions:

             transaction_type = str(
             transaction.get("type", "")
             ).strip().lower()

             try:
                   amount = float(transaction.get("amount", 0))
             except (ValueError, TypeError):
                   amount = 0.0

             if transaction_type == "income":
                total_income += amount

             elif transaction_type == "expense":
                  total_expense += amount
                  expense_count += 1

             category = str(
                transaction.get("category", "Other")
            ).strip()

             if not category:
                category = "Other"

             category_totals[category] = (
                category_totals.get(category, 0) + amount
            )


             if category_totals:
                top_category = max(
                category_totals,
                key=category_totals.get
        )

             top_category_amount = category_totals[top_category]
         else:
             top_category = "No expenses"
             top_category_amount = 0.0

         # Calculate savings rate
         if total_income > 0:
            savings = total_income - total_expense
            savings_rate = (savings / total_income) * 100
         else:
            savings_rate = 0.0

         # Calculate average expense
         if expense_count > 0:
            average_expense = total_expense / expense_count
         else:
            average_expense = 0.0

         return {
            "top_category": top_category,
            "top_category_amount": top_category_amount,
            "savings_rate": savings_rate,
            "average_expense": average_expense,
            "expense_count": expense_count
    }

    def calculate_health_score(self):
         """Calculate an overall financial health score out of 100."""

         transactions = self.transactions

         total_income = sum(
             float(t["amount"])
             for t in transactions
             if t["type"] == "Income"
         )         

         total_expenses = sum(
             float(t["amount"])
             for t in transactions
             if t["type"] == "Expense"
        )

          # No financial data
         if total_income <= 0:
             return {
                 "score": 0,
                 "status": "Add income to calculate your score.",
                 "messages": []
        }

         savings = total_income - total_expenses
         savings_rate = (savings / total_income) * 100

         score = 50
         messages = []

         # Savings rate
         if savings_rate >= 30:
             score += 25
             messages.append("✓ Excellent savings rate")
         elif savings_rate >= 20:
            score += 20
            messages.append("✓ Good savings rate")
         elif savings_rate >= 10:
            score += 10
            messages.append("⚠ Try to increase your savings")
         else:
            score -= 10
            messages.append("⚠ Your savings rate is low")

         # Expense vs income
         expense_ratio = (total_expenses / total_income) * 100

         if expense_ratio <= 50:
            score += 15
            messages.append("✓ Expenses are well controlled")
         elif expense_ratio <= 70:
            score += 10
            messages.append("✓ Expenses are under control")
         elif expense_ratio <= 90:
            messages.append("⚠ Expenses are getting high")
         else:
            score -= 15
            messages.append("⚠ Expenses are very high")


         budget = getattr(self, "budget_value", 0)
         if budget and budget > 0:
            if total_expenses <= budget:
                score += 10
                messages.append("✓ You are within your budget")
         else:
             score -= 10
             messages.append("⚠ You have exceeded your budget")

         # Keep score between 0 and 100
         score = max(0, min(100, score))

         if score >= 80:
            status = "Excellent 🎉"
         elif score >= 65:
            status = "Good 👍"
         elif score >= 50:
            status = "Fair 🙂"
         else:
            status = "Needs Improvement ⚠️"

         return {
            "score": score,
            "status": status,
            "messages": messages
    }

    # ========================================================
    # BUDGET CALCULATIONS
    # ========================================================

    def calculate_budget_status(self):

        total_expenses = 0

        for transaction in self.transactions:

            if transaction["type"] == "Expense":

                total_expenses += float(
                    transaction["amount"]
                )

        budget = self.budget_value

        remaining = budget - total_expenses

        if budget > 0:
            percentage = (
                total_expenses / budget
            ) * 100
        else:
            percentage = 0

        return budget, total_expenses, remaining, percentage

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
        self.refresh_budget()
        self.refresh_insights()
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

    # ========================================================
    # REFRESH BUDGET
    # ========================================================

    def refresh_budget(self):

        budget, spent, remaining, percentage = (
            self.calculate_budget_status()
        )

        # Update budget
        self.budget_label.config(
            text=f"₹{budget:,.2f}"
        )

        # Update spent amount
        self.spent_label.config(
            text=f"₹{spent:,.2f}"
        )

        # Update remaining amount
        self.remaining_label.config(
            text=f"₹{remaining:,.2f}"
        )

        # Update percentage
        self.percentage_label.config(
            text=f"{percentage:.1f}%"
        )

        # Update progress bar
        if budget > 0:

            progress = min(percentage, 100)

            self.budget_progress["value"] = progress

        else:

            self.budget_progress["value"] = 0

    
    def refresh_insights(self):
        """Update financial insights."""

        insights = self.calculate_insights()

        self.top_category_label.config(
        text=insights["top_category"]
    )

        self.top_category_amount_label.config(
        text=f"₹{insights['top_category_amount']:,.2f}"
    )

        self.savings_rate_label.config(
        text=f"{insights['savings_rate']:.2f}%"
    )

        self.average_expense_label.config(
        text=f"₹{insights['average_expense']:,.2f}"
    )

        self.expense_count_label.config(
        text=str(insights["expense_count"])
    )
            # Update financial health score
        health = self.calculate_health_score()

        self.health_score_label.config(
            text=f"{health['score']}/100"
        )

        self.health_status_label.config(
            text=health["status"]
        )

        self.health_message_label.config(
            text="\n".join(health["messages"])
        )            


    # ========================================================
    # BUDGET WARNING
    # ========================================================

    def check_budget_warning(self):

        budget, spent, remaining, percentage = (
            self.calculate_budget_status()
        )

        if budget <= 0:
            return

        # Budget exceeded
        if percentage >= 100:

            messagebox.showwarning(
                "Budget Exceeded",
                f"⚠️ Your monthly budget has been exceeded!\n\n"
                f"Budget: ₹{budget:,.2f}\n"
                f"Spent: ₹{spent:,.2f}\n"
                f"Exceeded by: ₹{abs(remaining):,.2f}"
            )

        # 80% warning
        elif percentage >= 80:

            messagebox.showwarning(
                "Budget Warning",
                f"⚠️ You are approaching your monthly budget.\n\n"
                f"Budget: ₹{budget:,.2f}\n"
                f"Spent: ₹{spent:,.2f}\n"
                f"Remaining: ₹{remaining:,.2f}\n"
                f"Used: {percentage:.1f}%"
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