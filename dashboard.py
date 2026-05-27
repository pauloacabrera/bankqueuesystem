# =========================================================
# MODERN BANKING DASHBOARD UI
# Banking Queue Management System
# CustomTkinter + SQLite
# Portfolio Quality Dashboard
# =========================================================

import customtkinter as ctk
from tkinter import ttk
import sqlite3
import queue_system
import reports
from datetime import datetime

# =========================================================
# APPEARANCE SETTINGS
# =========================================================

ctk.set_appearance_mode("light")

# =========================================================
# COLORS
# =========================================================

PRIMARY_RED = "#C8102E"
DARK_RED = "#A0001C"
WHITE = "#FFFFFF"
LIGHT_BG = "#F5F7FA"
TEXT_DARK = "#1F2937"
CARD_BORDER = "#E5E7EB"
GRAY_TEXT = "#6B7280"
SUCCESS = "#10B981"

# =========================================================
# WINDOW
# =========================================================

app = ctk.CTk()
app.geometry("1200x700")
app.title("Bank Queue Management System")
app.configure(fg_color=LIGHT_BG)

# =========================================================
# DATABASE STATS
# =========================================================

def load_dashboard_data():

    try:
        conn = sqlite3.connect("database/bank.db")
        cursor = conn.cursor()

        cursor.execute("""
        SELECT COUNT(*)
        FROM queues
        """)

        total_customers = cursor.fetchone()[0]

        cursor.execute("""
        SELECT COUNT(*)
        FROM queues
        WHERE status='Waiting'
        """)

        waiting_customers = cursor.fetchone()[0]

        cursor.execute("""
        SELECT COUNT(*)
        FROM queues
        WHERE status='Served'
        """)

        served_today = cursor.fetchone()[0]

        conn.close()

        return total_customers, waiting_customers, served_today

    except:

        return 124, 18, 96


# =========================================================
# MAIN LAYOUT
# =========================================================

main_container = ctk.CTkFrame(
    app,
    fg_color=LIGHT_BG
)

main_container.pack(fill="both", expand=True)

# =========================================================
# SIDEBAR
# =========================================================

sidebar = ctk.CTkFrame(
    main_container,
    width=250,
    fg_color=PRIMARY_RED,
    corner_radius=0
)

sidebar.pack(side="left", fill="y")

# =========================================================
# LOGO AREA
# =========================================================

logo_frame = ctk.CTkFrame(
    sidebar,
    fg_color="transparent"
)

logo_frame.pack(pady=35)

logo_icon = ctk.CTkLabel(
    logo_frame,
    text="🏦",
    font=("Segoe UI", 55)
)

logo_icon.pack()

bank_name = ctk.CTkLabel(
    logo_frame,
    text="UniBank",
    font=("Segoe UI", 20, "bold"),
    justify="center",
    text_color=WHITE
)

bank_name.pack(pady=10)

# =========================================================
# MENU TITLE
# =========================================================

menu_label = ctk.CTkLabel(
    sidebar,
    text="NAVIGATION",
    font=("Segoe UI", 13, "bold"),
    text_color="#FECACA"
)

menu_label.pack(anchor="w", padx=28, pady=(20, 10))

# =========================================================
# SIDEBAR BUTTON FUNCTION
# =========================================================

def sidebar_button(text, icon, command=None):

    button = ctk.CTkButton(
        sidebar,
        text=f"{icon}   {text}",
        width=210,
        height=50,
        corner_radius=12,
        fg_color="transparent",
        hover_color=DARK_RED,
        anchor="w",
        font=("Segoe UI", 15, "bold"),
        text_color=WHITE,
        command=command
    )

    button.pack(pady=8, padx=18)

    return button

# =========================================================
# SIDEBAR BUTTONS
# =========================================================

dashboard_btn = sidebar_button(
    "Dashboard",
    "📊"
)

queue_btn = sidebar_button(
    "Queue System",
    "🎟",
    queue_system.open_queue_window
)

report_btn = sidebar_button(
    "Export Reports",
    "📁",
    reports.export_report
)

display_btn = sidebar_button(
    "Customer Display",
    "📺"
)

settings_btn = sidebar_button(
    "Settings",
    "⚙"
)

logout_btn = sidebar_button(
    "Logout",
    "🚪",
    app.destroy
)

# =========================================================
# RIGHT CONTENT
# =========================================================

content = ctk.CTkFrame(
    main_container,
    fg_color=LIGHT_BG,
    corner_radius=0
)

content.pack(side="right", fill="both", expand=True)

# =========================================================
# TOP HEADER
# =========================================================

header = ctk.CTkFrame(
    content,
    height=85,
    fg_color=WHITE,
    corner_radius=18,
    border_width=1,
    border_color=CARD_BORDER
)

header.pack(fill="x", padx=25, pady=20)

dashboard_title = ctk.CTkLabel(
    header,
    text="Banking Dashboard",
    font=("Segoe UI", 30, "bold"),
    text_color=TEXT_DARK
)

dashboard_title.place(x=30, y=18)

subtitle = ctk.CTkLabel(
    header,
    text="Professional Queue Monitoring System",
    font=("Segoe UI", 14),
    text_color=GRAY_TEXT
)

subtitle.place(x=32, y=55)

date_label = ctk.CTkLabel(
    header,
    text=datetime.now().strftime("%B %d, %Y"),
    font=("Segoe UI", 15, "bold"),
    text_color=PRIMARY_RED
)

date_label.place(relx=0.93, rely=0.5, anchor="center")

# =========================================================
# DASHBOARD STATS
# =========================================================

total_customers, waiting_customers, served_today = load_dashboard_data()

stats_frame = ctk.CTkFrame(
    content,
    fg_color="transparent"
)

stats_frame.pack(fill="x", padx=25)

# =========================================================
# CARD FUNCTION
# =========================================================

def create_card(parent, title, value, icon):

    card = ctk.CTkFrame(
        parent,
        width=240,
        height=150,
        fg_color=WHITE,
        corner_radius=20,
        border_width=1,
        border_color=CARD_BORDER
    )

    card.pack(side="left", padx=10)

    icon_label = ctk.CTkLabel(
        card,
        text=icon,
        font=("Segoe UI", 36)
    )

    icon_label.place(x=22, y=22)

    title_label = ctk.CTkLabel(
        card,
        text=title,
        font=("Segoe UI", 15),
        text_color=GRAY_TEXT
    )

    title_label.place(x=22, y=85)

    value_label = ctk.CTkLabel(
        card,
        text=str(value),
        font=("Segoe UI", 34, "bold"),
        text_color=PRIMARY_RED
    )

    value_label.place(x=22, y=105)

    return card

# =========================================================
# STATS CARDS
# =========================================================

create_card(
    stats_frame,
    "Total Customers",
    total_customers,
    "👥"
)

create_card(
    stats_frame,
    "Waiting Customers",
    waiting_customers,
    "⏳"
)

create_card(
    stats_frame,
    "Served Today",
    served_today,
    "✅"
)

create_card(
    stats_frame,
    "Now Serving",
    "A-104",
    "🔔"
)

# =========================================================
# LOWER CONTENT AREA
# =========================================================

bottom_frame = ctk.CTkFrame(
    content,
    fg_color="transparent"
)

bottom_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=25
)

# =========================================================
# NOW SERVING DISPLAY
# =========================================================

display_card = ctk.CTkFrame(
    bottom_frame,
    fg_color=WHITE,
    corner_radius=20,
    border_width=1,
    border_color=CARD_BORDER
)

display_card.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 15)
)

display_title = ctk.CTkLabel(
    display_card,
    text="REAL-TIME QUEUE DISPLAY",
    font=("Segoe UI", 22, "bold"),
    text_color=TEXT_DARK
)

display_title.pack(anchor="w", padx=25, pady=20)

serving_text = ctk.CTkLabel(
    display_card,
    text="NOW SERVING",
    font=("Segoe UI", 24),
    text_color=GRAY_TEXT
)

serving_text.pack(pady=(60, 5))

queue_number = ctk.CTkLabel(
    display_card,
    text="A-104",
    font=("Segoe UI", 85, "bold"),
    text_color=PRIMARY_RED
)

queue_number.pack()

service_text = ctk.CTkLabel(
    display_card,
    text="General Banking Service",
    font=("Segoe UI", 18),
    text_color=TEXT_DARK
)

service_text.pack(pady=8)

status_indicator = ctk.CTkLabel(
    display_card,
    text="● LIVE",
    font=("Segoe UI", 15, "bold"),
    text_color=SUCCESS
)

status_indicator.pack(pady=10)

# =========================================================
# QUICK ACTIONS PANEL
# =========================================================

actions_panel = ctk.CTkFrame(
    bottom_frame,
    width=300,
    fg_color=WHITE,
    corner_radius=20,
    border_width=1,
    border_color=CARD_BORDER
)

actions_panel.pack(side="right", fill="y")

actions_title = ctk.CTkLabel(
    actions_panel,
    text="QUICK ACTIONS",
    font=("Segoe UI", 20, "bold"),
    text_color=TEXT_DARK
)

actions_title.pack(anchor="w", padx=20, pady=20)

# =========================================================
# ACTION BUTTON FUNCTION
# =========================================================

def action_button(text, color, hover, command=None):

    btn = ctk.CTkButton(
        actions_panel,
        text=text,
        width=240,
        height=52,
        corner_radius=14,
        fg_color=color,
        hover_color=hover,
        font=("Segoe UI", 15, "bold"),
        command=command
    )

    btn.pack(pady=10)

    return btn

# =========================================================
# ACTION BUTTONS
# =========================================================

action_button(
    "Generate Queue Number",
    PRIMARY_RED,
    DARK_RED,
    queue_system.open_queue_window
)

action_button(
    "Call Next Customer",
    SUCCESS,
    "#059669"
)

action_button(
    "Export CSV Reports",
    "#111827",
    "#1F2937",
    reports.export_report
)

action_button(
    "Refresh Dashboard",
    "#2563EB",
    "#1D4ED8"
)

# =========================================================
# FOOTER
# =========================================================

footer = ctk.CTkLabel(
    content,
    text="Bank Queue Management System • Premium Banking UI • CustomTkinter",
    font=("Segoe UI", 12),
    text_color="#9CA3AF"
)

footer.pack(side="bottom", pady=10)

# =========================================================
# START APPLICATION
# =========================================================

app.mainloop()