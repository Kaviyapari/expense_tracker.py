mport tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt

conn = sqlite3.connect("expenses.db")
c = conn.cursor()
c.execute("""
CREATE TABiLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    date TEXT
)
""")
conn.commit()

def add_expense():
    try:
        amt = float(amount_entry.get())
        cat = category_var.get()
        date = date_entry.get()
        if not date:
            date = datetime.now().strftime("%Y-%m-%d")

        c.execute("INSERT INTO expenses (amount, category, date) VALUES (?, ?, ?)", (amt, cat, date))
        conn.commit()
        messagebox.showinfo("Success", "Expense added!")
        amount_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)
    except ValueError:
        messagebox.showerror("Error", "Invalid amount!")

def show_expenses():
    for row in tree.get_children():
        tree.delete(row)
    c.execute("SELECT amount, category, date FROM expenses")
    rows = c.fetchall()
    for r in rows:
        tree.insert("", tk.END, values=r)

def show_total():
    c.execute("SELECT SUM(amount) FROM expenses")
    total = c.fetchone()[0]
    total = total if total else 0
    messagebox.showinfo("Monthly Total", f"Total expenses: ₹{total:.2f}")

def show_chart():
    c.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    data = c.fetchall()
    if data:
        categories = [row[0] for row in data]
        amounts = [row[1] for row in data]
        plt.figure(figsize=(5,5))
        plt.pie(amounts, labels=categories, autopct='%1.1f%%')
        plt.title("Expenses by Category")
        plt.show()
    else:
        messagebox.showinfo("No Data", "No expenses to display.")

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("500x500")

frame = ttk.LabelFrame(root, text="Add Expense")
frame.pack(padx=10, pady=10, fill="x")

ttk.Label(frame, text="Amount (₹):").grid(row=0, column=0, padx=5, pady=5)
amount_entry = ttk.Entry(frame)
amount_entry.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(frame, text="Category:").grid(row=1, column=0, padx=5, pady=5)
category_var = tk.StringVar()
category_combo = ttk.Combobox(frame, textvariable=category_var)
category_combo['values'] = ("Food", "Travel", "Shopping", "Others")
category_combo.grid(row=1, column=1, padx=5, pady=5)
category_combo.current(0)
ttk.Label(frame, text="Date (YYYY-MM-DD):").grid(row=2, column=0, padx=5, pady=5)
date_entry = ttk.Entry(frame)
date_entry.grid(row=2, column=1, padx=5, pady=5)
ttk.Button(frame, text="Add", command=add_expense).grid(row=3, column=0, columnspan=2, pady=10)
tree_frame = ttk.LabelFrame(root, text="Expenses")
tree_frame.pack(padx=10, pady=10, fill="both", expand=True)
tree = ttk.Treeview(tree_frame, columns=("Amount", "Category", "Date"), show="headings")
tree.heading("Amount", text="Amount (₹)")
tree.heading("Category", text="Category")
tree.heading("Date", text="Date")
tree.pack(fill="both", expand=True)
btn_frame = ttk.Frame(root)
btn_frame.pack(pady=10)
ttk.Button(btn_frame, text="Show Expenses", command=show_expenses).grid(row=0, column=0, padx=5)
ttk.Button(btn_frame, text="Show Total", command=show_total).grid(row=0, column=1, padx=5)
ttk.Button(btn_frame, text="Show Pie Chart", command=show_chart).grid(row=0, column=2, padx=5)
root.mainloop()

