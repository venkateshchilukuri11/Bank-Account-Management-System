import tkinter as tk
from tkinter import messagebox

from bank import login
from gui import create_gui


def login_window():

    root = tk.Tk()

    root.title("Bank Login")
    root.geometry("450x300")
    root.configure(bg="lightblue")
    root.resizable(False, False)

    # -------------------------
    # Heading
    # -------------------------

    heading = tk.Label(
        root,
        text="BANK LOGIN",
        font=("Arial", 20, "bold"),
        bg="navy",
        fg="white",
        pady=10
    )

    heading.pack(fill="x")

    # -------------------------
    # Login Frame
    # -------------------------

    frame = tk.Frame(
        root,
        bg="white",
        bd=2,
        relief="solid"
    )

    frame.place(x=50, y=70, width=350, height=180)

    # Email

    tk.Label(
        frame,
        text="Email",
        bg="white",
        font=("Arial", 11)
    ).place(x=20, y=30)

    email_entry = tk.Entry(frame, width=25)
    email_entry.place(x=100, y=30)

    # PIN

    tk.Label(
        frame,
        text="PIN",
        bg="white",
        font=("Arial", 11)
    ).place(x=20, y=70)

    pin_entry = tk.Entry(
        frame,
        show="*",
        width=25
    )

    pin_entry.place(x=100, y=70)

    # -------------------------
    # Login Function
    # -------------------------

    def check_login():

        email = email_entry.get()
        pin = pin_entry.get()

        if email == "" or pin == "":
            messagebox.showerror(
                "Error",
                "Please enter Email and PIN"
            )
            return

        user = login(email, pin)

        if user:

            messagebox.showinfo(
                "Success",
                f"Welcome {user[1]}"
            )

            root.destroy()

            create_gui()

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid Email or PIN"
            )

    # -------------------------
    # Login Button
    # -------------------------

    login_button = tk.Button(
        frame,
        text="LOGIN",
        bg="green",
        fg="white",
        font=("Arial", 11, "bold"),
        width=15,
        command=check_login
    )

    login_button.place(x=95, y=120)

    root.mainloop()