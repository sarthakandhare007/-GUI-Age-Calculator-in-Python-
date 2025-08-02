import tkinter as tk
from tkinter import messagebox
from datetime import date

def calculate_age():
    try:
        year = int(entry_year.get())
        month = int(entry_month.get())
        day = int(entry_day.get())
        birth_date = date(year, month, day)
        today = date.today()

        years = today.year - birth_date.year
        months = today.month - birth_date.month
        days = today.day - birth_date.day

        if days < 0:
            months -= 1
            days += 30  # Approximation

        if months < 0:
            years -= 1
            months += 12

        result_label.config(
            text=f"🎉 You are {years} years, {months} months, and {days} days old."
        )

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers for date.")

# GUI Setup
root = tk.Tk()
root.title("Age Calculator")
root.geometry("350x300")
root.configure(bg="#f0f0f0")

# Title Label
title = tk.Label(root, text="🧮 Age Calculator", font=("Arial", 18, "bold"), bg="#f0f0f0")
title.pack(pady=10)

# Entry Fields
frame = tk.Frame(root, bg="#f0f0f0")
frame.pack(pady=10)

tk.Label(frame, text="Year:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, padx=5, pady=5)
entry_year = tk.Entry(frame)
entry_year.grid(row=0, column=1)

tk.Label(frame, text="Month:", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, padx=5, pady=5)
entry_month = tk.Entry(frame)
entry_month.grid(row=1, column=1)

tk.Label(frame, text="Day:", font=("Arial", 12), bg="#f0f0f0").grid(row=2, column=0, padx=5, pady=5)
entry_day = tk.Entry(frame)
entry_day.grid(row=2, column=1)

# Calculate Button
calc_button = tk.Button(root, text="Calculate Age", font=("Arial", 12), bg="#4CAF50", fg="white", command=calculate_age)
calc_button.pack(pady=15)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 12), bg="#f0f0f0")
result_label.pack()

# Start GUI
root.mainloop()
import tkinter as tk
from tkinter import messagebox
from datetime import date

def calculate_age():
    try:
        year = int(entry_year.get())
        month = int(entry_month.get())
        day = int(entry_day.get())
        birth_date = date(year, month, day)
        today = date.today()

        years = today.year - birth_date.year
        months = today.month - birth_date.month
        days = today.day - birth_date.day

        if days < 0:
            months -= 1
            days += 30  # Approximation

        if months < 0:
            years -= 1
            months += 12

        result_label.config(
            text=f"🎉 You are {years} years, {months} months, and {days} days old."
        )

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers for date.")

# GUI Setup
root = tk.Tk()
root.title("Age Calculator")
root.geometry("350x300")
root.configure(bg="#f0f0f0")

# Title Label
title = tk.Label(root, text="🧮 Age Calculator", font=("Arial", 18, "bold"), bg="#f0f0f0")
title.pack(pady=10)

# Entry Fields
frame = tk.Frame(root, bg="#f0f0f0")
frame.pack(pady=10)

tk.Label(frame, text="Year:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, padx=5, pady=5)
entry_year = tk.Entry(frame)
entry_year.grid(row=0, column=1)

tk.Label(frame, text="Month:", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, padx=5, pady=5)
entry_month = tk.Entry(frame)
entry_month.grid(row=1, column=1)

tk.Label(frame, text="Day:", font=("Arial", 12), bg="#f0f0f0").grid(row=2, column=0, padx=5, pady=5)
entry_day = tk.Entry(frame)
entry_day.grid(row=2, column=1)

# Calculate Button
calc_button = tk.Button(root, text="Calculate Age", font=("Arial", 12), bg="#4CAF50", fg="white", command=calculate_age)
calc_button.pack(pady=15)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 12), bg="#f0f0f0")
result_label.pack()

# Start GUI
root.mainloop()
