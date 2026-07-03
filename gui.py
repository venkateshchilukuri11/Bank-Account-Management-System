from tkinter import messagebox

from plyer import email
from bank import (
    create_account,
    deposit,
    withdraw,
    get_transactions,
    delete_account,
    recover_account
)
import tkinter as tk
from tkinter import ttk


def create_gui():

    root = tk.Tk()

    root.title("Bank Account Management System")
    root.geometry("1000x650")
    root.configure(bg="lightblue")
    root.resizable(False, False)

    # ==========================
    # Heading
    # ==========================

    heading = tk.Label(
        root,
        text="Bank Account Management System",
        font=("Arial", 20, "bold"),
        bg="navy",
        fg="white",
        pady=10
    )

    heading.pack(fill="x")

    # ==========================
    # Left Frame
    # ==========================

    left_frame = tk.LabelFrame(
        root,
        text="Create Account",
        font=("Arial", 13, "bold"),
        bg="white",
        padx=15,
        pady=10
    )

    left_frame.place(x=20, y=70, width=450, height=430)

    # Name
    tk.Label(left_frame, text="Name", bg="white", font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=8)
    name_entry = tk.Entry(left_frame, width=28)
    name_entry.grid(row=0, column=1)

    # Email
    tk.Label(left_frame, text="Email", bg="white", font=("Arial", 11)).grid(row=1, column=0, sticky="w", pady=8)
    email_entry = tk.Entry(left_frame, width=28)
    email_entry.grid(row=1, column=1)

    # Phone
    tk.Label(left_frame, text="Phone", bg="white", font=("Arial", 11)).grid(row=2, column=0, sticky="w", pady=8)
    phone_entry = tk.Entry(left_frame, width=28)
    phone_entry.grid(row=2, column=1)

    # PIN
    tk.Label(left_frame, text="PIN", bg="white", font=("Arial", 11)).grid(row=3, column=0, sticky="w", pady=8)
    pin_entry = tk.Entry(left_frame, width=28, show="*")
    pin_entry.grid(row=3, column=1)

    # Security Question
    tk.Label(left_frame, text="Security Question", bg="white", font=("Arial", 11)).grid(row=4, column=0, sticky="w", pady=8)
    question_entry = tk.Entry(left_frame, width=28)
    question_entry.grid(row=4, column=1)

    # Answer
    tk.Label(left_frame, text="Answer", bg="white", font=("Arial", 11)).grid(row=5, column=0, sticky="w", pady=8)
    answer_entry = tk.Entry(left_frame, width=28)
    answer_entry.grid(row=5, column=1)

    def save_account():

        name = name_entry.get()
        email = email_entry.get()
        phone = phone_entry.get()
        pin = pin_entry.get()
        question = question_entry.get()
        answer = answer_entry.get()

        if not name or not email or not phone or not pin:
            messagebox.showerror("Error", "Please fill all required fields")
            return

        status = create_account(
            name,
            email,
            phone,
            pin,
            question,
            answer
        )

        if status:
            messagebox.showinfo("Success", "Account Created Successfully")

            name_entry.delete(0, tk.END)
            email_entry.delete(0, tk.END)
            phone_entry.delete(0, tk.END)
            pin_entry.delete(0, tk.END)
            question_entry.delete(0, tk.END)
            answer_entry.delete(0, tk.END)

        else:
            messagebox.showerror("Error", "Email already exists")
    
    def deposit_money():

     account_id = account_entry.get()

     amount = amount_entry.get()


     if not account_id or not amount:
        messagebox.showerror(
            "Error",
            "Please enter Account ID and Amount"
        )
        return

     status = deposit(account_id, amount)

     if status:
        messagebox.showinfo(
            "Success",
            "Amount Deposited Successfully"
        )

        account_entry.delete(0, tk.END)
        amount_entry.delete(0, tk.END)

     else:
        messagebox.showerror(
            "Error",
            "Account Not Found"
        )

    def withdraw_money():


       account_id = account_entry.get()
       amount = amount_entry.get()

       if not account_id or not amount:
        messagebox.showerror(
            "Error",
            "Please enter Account ID and Amount"
        )
        return

       result = withdraw(account_id, amount)

       if result == "Success":

        messagebox.showinfo(
            "Success",
            "Amount Withdrawn Successfully"
        )

        account_entry.delete(0, tk.END)
        amount_entry.delete(0, tk.END)

       elif result == "Insufficient Balance":
        
            messagebox.showerror(
            "Error",
            "Insufficient Balance"
        )

       else:
           messagebox.showerror(
            "Error",
            "Account Not Found"
        )
    
    def view_transactions():
       account_id = account_entry.get()


       if account_id == "":
        messagebox.showerror(
            "Error",
            "Please enter Account ID"
        )
        return

    # Clear old rows
       for row in tree.get_children():
        tree.delete(row)

    # Load transactions
       transactions = get_transactions(account_id)

       for transaction in transactions:
        tree.insert("", tk.END, values=transaction)

    def delete_account_gui():
        print("Delete button clicked")


        account_id = account_entry.get()

        if account_id == "":
         messagebox.showerror(
            "Error",
            "Please enter Account ID"
        )
         return

        status = delete_account(account_id)

        if status:
         messagebox.showinfo(
            "Success",
            "Account Deleted Successfully"
        )

        account_entry.delete(0, tk.END)

        # Clear transaction table
        for row in tree.get_children():
            tree.delete(row)

        else:
         messagebox.showerror(
            "Error",
            "Account Not Found"
        )
    
    def recover_account_gui():

        email = email_entry.get()
        answer = answer_entry.get()

        print(email)
        print(answer)

        if email == "" or answer == "":
          messagebox.showerror(
            "Error",
            "Enter Email and Answer"
        )
          return

        account = recover_account(email, answer)
        if account:
           messagebox.showinfo(
            "Recovered",
            f"""Account ID : {account[0]}

Name : {account[1]}

Phone : {account[2]}

Balance : ₹{account[3]}

Security Question : {account[4]}
"""
        )

        else:
            messagebox.showerror(
            "Error",
            "Invalid Email or Answer"
        )
    



    tk.Button(
    left_frame,
    text="Create Account",
    bg="green",
    fg="white",
    width=18,
    command=save_account
).grid(row=6, column=1, pady=20)

    # ==========================
    # Right Frame
    # ==========================

    right_frame = tk.LabelFrame(
        root,
        text="Transactions",
        font=("Arial", 13, "bold"),
        bg="white",
        padx=15,
        pady=10
    )

    right_frame.place(x=520, y=70, width=450, height=430)

    tk.Label(right_frame, text="Account ID", bg="white").grid(row=0, column=0, sticky="w", pady=8)
    account_entry = tk.Entry(right_frame, width=25)
    account_entry.grid(row=0, column=1)

    tk.Label(right_frame, text="Amount", bg="white").grid(row=1, column=0, sticky="w", pady=8)
    amount_entry = tk.Entry(right_frame, width=25)
    amount_entry.grid(row=1, column=1)

    tk.Button(right_frame, text="Deposit", width=18, bg="green", fg="white",command=deposit_money).grid(row=2, column=0, pady=8)

    tk.Button(right_frame, text="Withdraw", width=18, bg="orange",command=withdraw_money).grid(row=2, column=1)

    tk.Button(right_frame, text="Delete Account", width=18, bg="red", fg="white",command=delete_account_gui).grid(row=3, column=0, pady=8)

    tk.Button(right_frame, text="Recover", width=18, command=recover_account_gui).grid(row=3, column=1)

    tk.Button(right_frame, text="View Transactions", width=40, command=view_transactions).grid(row=4, column=0, columnspan=2, pady=15)

    # ==========================
    # Transaction Table
    # ==========================

    columns = ("Type", "Amount", "Date & Time")

    tree = ttk.Treeview(root, columns=columns, show="headings", height=6)

    tree.heading("Type", text="Transaction Type")
    tree.heading("Amount", text="Amount")
    tree.heading("Date & Time", text="Date & Time")

    tree.column("Type", width=200)
    tree.column("Amount", width=150)
    tree.column("Date & Time", width=300)

    tree.place(x=20, y=520, width=950, height=110)

    root.mainloop()
        # Answer
    