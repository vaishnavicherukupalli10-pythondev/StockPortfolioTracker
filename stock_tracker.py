import tkinter as tk
from tkinter import ttk, messagebox
import os

# Create data folder automatically
if not os.path.exists("data"):
    os.makedirs("data")

# Stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 170,
    "MSFT": 450,
    "AMZN": 200
}

portfolio = []
total_value = 0


def add_stock():
    global total_value

    stock = stock_var.get().upper()

    try:
        qty = int(quantity_entry.get())

        if qty <= 0:
            messagebox.showerror(
                "Invalid Input",
                "Quantity must be greater than 0"
            )
            return

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter a valid quantity"
        )
        return

    if stock not in stocks:
        messagebox.showerror(
            "Error",
            "Stock not available"
        )
        return

    price = stocks[stock]
    investment = price * qty

    portfolio.append(
        [stock, qty, price, investment]
    )

    tree.insert(
        "",
        tk.END,
        values=(stock, qty, price, investment)
    )

    total_value += investment

    total_label.config(
        text=f"Total Investment: ${total_value}"
    )

    quantity_entry.delete(0, tk.END)


def save_portfolio():

    with open(
        "data/portfolio.txt",
        "w"
    ) as file:

        file.write("STOCK PORTFOLIO REPORT\n")
        file.write("=" * 40 + "\n\n")

        for item in portfolio:
            file.write(
                f"{item[0]} | "
                f"Qty={item[1]} | "
                f"Price=${item[2]} | "
                f"Value=${item[3]}\n"
            )

        file.write(
            f"\nTotal Investment = ${total_value}"
        )

    messagebox.showinfo(
        "Success",
        "Portfolio Saved!"
    )


# ---------------- WINDOW ----------------

root = tk.Tk()
root.title("Stock Portfolio Tracker")
root.geometry("750x550")
root.resizable(False, False)

# Heading
heading = tk.Label(
    root,
    text="📊 Stock Portfolio Tracker",
    font=("Arial", 20, "bold")
)

heading.pack(pady=10)

# Input Frame
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(
    frame,
    text="Stock"
).grid(row=0, column=0, padx=10)

stock_var = tk.StringVar()

stock_box = ttk.Combobox(
    frame,
    textvariable=stock_var,
    values=list(stocks.keys()),
    state="readonly"
)

stock_box.grid(row=0, column=1)

# Default stock selected
stock_box.set("AAPL")

tk.Label(
    frame,
    text="Quantity"
).grid(row=0, column=2, padx=10)

quantity_entry = tk.Entry(frame)
quantity_entry.grid(row=0, column=3)

# Add Button
add_btn = tk.Button(
    root,
    text="Add Stock",
    command=add_stock,
    width=20
)

add_btn.pack(pady=10)

# Table
columns = (
    "Stock",
    "Quantity",
    "Price",
    "Investment"
)

tree = ttk.Treeview(
    root,
    columns=columns,
    show="headings"
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)

tree.pack(
    fill="both",
    expand=True,
    padx=20
)

# Total Label
total_label = tk.Label(
    root,
    text="Total Investment: $0",
    font=("Arial", 14, "bold")
)

total_label.pack(pady=10)

# Save Button
save_btn = tk.Button(
    root,
    text="Save Portfolio",
    command=save_portfolio,
    width=20
)

save_btn.pack(pady=5)

# Exit Button
exit_btn = tk.Button(
    root,
    text="Exit App",
    command=root.destroy,
    width=20
)

exit_btn.pack(pady=5)

# Run Application
root.mainloop()