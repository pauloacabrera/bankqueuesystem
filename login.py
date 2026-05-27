
import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
import sqlite3


ctk.set_appearance_mode("light")


PRIMARY_RED = "#C8102E"
DARK_RED = "#A0001C"
WHITE = "#FFFFFF"
LIGHT_BG = "#F5F7FA"
TEXT_DARK = "#1F2937"
CARD_BG = "#FFFFFF"
BORDER_COLOR = "#E5E7EB"


app = ctk.CTk()
app.geometry("1200x700")
app.title("Bank Queue Management System")
app.configure(fg_color=LIGHT_BG)
app.resizable(True, True)

# -------------------------------
# LOGIN FUNCTION
# -------------------------------

def login():

    username = username_entry.get()
    password = password_entry.get()

    if username == "" or password == "":
        messagebox.showwarning(
            "Missing Fields",
            "Please enter username and password."
        )
        return

    try:
        conn = sqlite3.connect("database/bank.db")
        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM users
        WHERE username=? AND password=?
        """, (username, password))

        user = cursor.fetchone()

        conn.close()

        if user:

            messagebox.showinfo(
                "Login Success",
                "Welcome to Banking Queue Management System"
            )

            app.destroy()

            import dashboard

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid username or password."
            )

    except Exception as e:

        messagebox.showerror(
            "Database Error",
            f"Error: {e}"
        )

# -------------------------------
# LEFT SIDE PANEL
# -------------------------------

left_frame = ctk.CTkFrame(
    app,
    fg_color=PRIMARY_RED,
    corner_radius=0
)

left_frame.pack(side="left", fill="both", expand=True)

# -------------------------------
# BANK LOGO AREA
# -------------------------------

logo_frame = ctk.CTkFrame(
    left_frame,
    fg_color="transparent"
)

logo_frame.place(relx=0.5, rely=0.45, anchor="center")

logo_icon = ctk.CTkLabel(
    logo_frame,
    text="🏦",
    font=("Segoe UI", 70)
)

logo_icon.pack(pady=(0, 20))

bank_title = ctk.CTkLabel(
    logo_frame,
    text="UniBank",
    font=("Segoe UI", 32, "bold"),
    text_color=WHITE,
    justify="center"
)

bank_title.pack()

bank_subtitle = ctk.CTkLabel(
    logo_frame,
    text="Professional Banking Operations Platform",
    font=("Segoe UI", 16),
    text_color="#FDECEC"
)

bank_subtitle.pack(pady=15)

# -------------------------------
# RIGHT SIDE LOGIN CARD
# -------------------------------

right_frame = ctk.CTkFrame(
    app,
    fg_color=LIGHT_BG,
    corner_radius=0,
    width=500
)

right_frame.pack(side="right", fill="both")

# -------------------------------
# LOGIN CARD CONTAINER
# -------------------------------

login_card = ctk.CTkFrame(
    right_frame,
    width=420,
    height=520,
    fg_color=CARD_BG,
    corner_radius=25,
    border_width=1,
    border_color=BORDER_COLOR
)

login_card.place(relx=0.5, rely=0.5, anchor="center")


welcome_label = ctk.CTkLabel(
    login_card,
    text="Welcome Back",
    font=("Segoe UI", 34, "bold"),
    text_color=TEXT_DARK
)

welcome_label.pack(pady=(50, 10))

subtitle_label = ctk.CTkLabel(
    login_card,
    text="Login to continue banking operations",
    font=("Segoe UI", 15),
    text_color="#6B7280"
)

subtitle_label.pack(pady=(0, 40))

# -------------------------------
# USERNAME LABEL
# -------------------------------

username_label = ctk.CTkLabel(
    login_card,
    text="Username",
    font=("Segoe UI", 14, "bold"),
    text_color=TEXT_DARK
)

username_label.pack(anchor="w", padx=50)

# -------------------------------
# USERNAME ENTRY
# -------------------------------

username_entry = ctk.CTkEntry(
    login_card,
    placeholder_text="Enter your username",
    width=320,
    height=50,
    corner_radius=12,
    border_width=1,
    border_color="#D1D5DB",
    fg_color=WHITE,
    text_color=TEXT_DARK,
    font=("Segoe UI", 14)
)

username_entry.pack(pady=(8, 25))

# -------------------------------
# PASSWORD LABEL
# -------------------------------

password_label = ctk.CTkLabel(
    login_card,
    text="Password",
    font=("Segoe UI", 14, "bold"),
    text_color=TEXT_DARK
)

password_label.pack(anchor="w", padx=50)

# -------------------------------
# PASSWORD ENTRY
# -------------------------------

password_entry = ctk.CTkEntry(
    login_card,
    placeholder_text="Enter your password",
    show="•",
    width=320,
    height=50,
    corner_radius=12,
    border_width=1,
    border_color="#D1D5DB",
    fg_color=WHITE,
    text_color=TEXT_DARK,
    font=("Segoe UI", 14)
)

password_entry.pack(pady=(8, 35))

# -------------------------------
# LOGIN BUTTON
# -------------------------------

login_button = ctk.CTkButton(
    login_card,
    text="LOGIN",
    command=login,
    width=320,
    height=50,
    corner_radius=14,
    fg_color=PRIMARY_RED,
    hover_color=DARK_RED,
    text_color=WHITE,
    font=("Segoe UI", 15, "bold"),
    cursor="hand2"
)

login_button.pack(pady=10)

# -------------------------------
# FOOTER TEXT
# -------------------------------

footer_label = ctk.CTkLabel(
    login_card,
    text="Secure Internal Banking Access",
    font=("Segoe UI", 12),
    text_color="#9CA3AF"
)

footer_label.pack(side="bottom", pady=30)

# -------------------------------
# ENTER KEY SUPPORT
# -------------------------------

app.bind("<Return>", lambda event: login())

# -------------------------------
# START APP
# -------------------------------

app.mainloop()