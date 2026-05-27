# =========================================================
# MODERN BANKING QUEUE MANAGEMENT SYSTEM
# Premium Queue Management UI
# CustomTkinter + SQLite
# Portfolio Quality Banking Software
# =========================================================

import customtkinter as ctk
from tkinter import messagebox
import sqlite3
import os

# =========================================================
# APPEARANCE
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
GRAY_TEXT = "#6B7280"
CARD_BORDER = "#E5E7EB"
SUCCESS = "#10B981"
WARNING = "#F59E0B"

# =========================================================
# DATABASE SETUP
# =========================================================

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect("database/bank.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS queues (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    queue_no TEXT,
    customer_name TEXT,
    service_type TEXT,
    priority TEXT,
    status TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS current_serving (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    queue_no TEXT,
    customer_name TEXT
)
""")

conn.commit()
conn.close()

# =========================================================
# GLOBAL VARIABLES
# =========================================================

window = None
queue_table = None
serving_number = None
search_entry = None
customer_entry = None
service_entry = None
priority_menu = None

# =========================================================
# DATABASE FUNCTIONS
# =========================================================

def get_next_queue_number(priority):

    conn = sqlite3.connect("database/bank.db")
    cursor = conn.cursor()

    prefix = "P" if priority == "Priority" else "A"

    cursor.execute("""
    SELECT queue_no
    FROM queues
    WHERE queue_no LIKE ?
    ORDER BY id DESC
    LIMIT 1
    """, (prefix + "%",))

    last = cursor.fetchone()

    conn.close()

    if last:
        number = int(last[0][1:]) + 1
    else:
        number = 1

    return f"{prefix}{number:03}"


# =========================================================
# LOAD CURRENT SERVING
# =========================================================

def load_current_serving():

    conn = sqlite3.connect("database/bank.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT queue_no
    FROM current_serving
    ORDER BY id DESC
    LIMIT 1
    """)

    current = cursor.fetchone()

    conn.close()

    if current:
        serving_number.configure(text=current[0])
    else:
        serving_number.configure(text="---")


# =========================================================
# LOAD QUEUES
# =========================================================

def load_queues():

    queue_table.delete("1.0", "end")

    conn = sqlite3.connect("database/bank.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT queue_no, customer_name, service_type, priority
    FROM queues
    WHERE status='Waiting'
    ORDER BY
        CASE WHEN priority='Priority' THEN 1 ELSE 2 END,
        id ASC
    """)

    rows = cursor.fetchall()

    conn.close()

    queue_table.insert(
        "end",
        "QUEUE    CUSTOMER NAME          SERVICE              TYPE\n"
    )

    queue_table.insert(
        "end",
        "--------------------------------------------------------------\n"
    )

    for row in rows:

        queue_table.insert(
            "end",
            f"{row[0]:<10} {row[1]:<22} {row[2]:<20} {row[3]}\n"
        )


# =========================================================
# GENERATE QUEUE
# =========================================================

def generate_queue():

    customer = customer_entry.get()
    service = service_entry.get()
    priority = priority_menu.get()

    if customer == "" or service == "":

        messagebox.showerror(
            "Missing Fields",
            "Please complete all customer information."
        )

        return

    queue_no = get_next_queue_number(priority)

    conn = sqlite3.connect("database/bank.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO queues
    (queue_no, customer_name, service_type, priority, status)
    VALUES (?, ?, ?, ?, ?)
    """, (queue_no, customer, service, priority, "Waiting"))

    conn.commit()
    conn.close()

    customer_entry.delete(0, "end")
    service_entry.delete(0, "end")

    load_queues()

    messagebox.showinfo(
        "Queue Created",
        f"Queue Number {queue_no} successfully generated."
    )


# =========================================================
# CALL NEXT CUSTOMER
# =========================================================

def next_customer():

    conn = sqlite3.connect("database/bank.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, queue_no, customer_name
    FROM queues
    WHERE status='Waiting'
    ORDER BY
        CASE WHEN priority='Priority' THEN 1 ELSE 2 END,
        id ASC
    LIMIT 1
    """)

    customer = cursor.fetchone()

    if customer:

        cursor.execute("""
        UPDATE queues
        SET status='Serving'
        WHERE id=?
        """, (customer[0],))

        cursor.execute("DELETE FROM current_serving")

        cursor.execute("""
        INSERT INTO current_serving
        (queue_no, customer_name)
        VALUES (?, ?)
        """, (customer[1], customer[2]))

        conn.commit()

        serving_number.configure(text=customer[1])

    conn.close()

    load_queues()


# =========================================================
# COMPLETE TRANSACTION
# =========================================================

def complete_customer():

    conn = sqlite3.connect("database/bank.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE queues
    SET status='Completed'
    WHERE status='Serving'
    """)

    conn.commit()
    conn.close()

    serving_number.configure(text="---")

    load_queues()


# =========================================================
# SEARCH QUEUE
# =========================================================

def search_queue():

    keyword = search_entry.get()

    queue_table.delete("1.0", "end")

    conn = sqlite3.connect("database/bank.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT queue_no, customer_name, service_type, priority
    FROM queues
    WHERE customer_name LIKE ?
    AND status='Waiting'
    """, (f"%{keyword}%",))

    rows = cursor.fetchall()

    conn.close()

    for row in rows:

        queue_table.insert(
            "end",
            f"{row[0]} | {row[1]} | {row[2]} | {row[3]}\n"
        )


# =========================================================
# AUTO REFRESH
# =========================================================

def auto_refresh():

    if window and window.winfo_exists():

        load_queues()
        load_current_serving()

        window.after(3000, auto_refresh)


# =========================================================
# MAIN QUEUE WINDOW
# =========================================================

def open_queue_window():

    global window
    global queue_table
    global serving_number
    global search_entry
    global customer_entry
    global service_entry
    global priority_menu

    # =====================================================
    # WINDOW
    # =====================================================

    window = ctk.CTkToplevel()

    window.geometry("1200x700")
    window.title("Queue Management System")
    window.configure(fg_color=LIGHT_BG)

    # =====================================================
    # SIDEBAR
    # =====================================================

    sidebar = ctk.CTkFrame(
        window,
        width=250,
        fg_color=PRIMARY_RED,
        corner_radius=0
    )

    sidebar.pack(side="left", fill="y")

    # =====================================================
    # LOGO
    # =====================================================

    logo_icon = ctk.CTkLabel(
        sidebar,
        text="🏦",
        font=("Segoe UI", 55)
    )

    logo_icon.pack(pady=(40, 10))

    bank_label = ctk.CTkLabel(
        sidebar,
        text="UniBank",
        font=("Segoe UI", 22, "bold"),
        text_color=WHITE,
        justify="center"
    )

    bank_label.pack()

    # =====================================================
    # MENU
    # =====================================================

    menu_title = ctk.CTkLabel(
        sidebar,
        text="QUEUE OPERATIONS",
        font=("Segoe UI", 14, "bold"),
        text_color="#FECACA"
    )

    menu_title.pack(anchor="w", padx=28, pady=(40, 10))

    # =====================================================
    # SIDEBAR BUTTONS
    # =====================================================

    def sidebar_button(text):

        btn = ctk.CTkButton(
            sidebar,
            text=text,
            width=210,
            height=50,
            corner_radius=12,
            fg_color="transparent",
            hover_color=DARK_RED,
            anchor="w",
            font=("Segoe UI", 15, "bold"),
            text_color=WHITE
        )

        btn.pack(pady=8, padx=18)

    sidebar_button("📊 Dashboard")
    sidebar_button("🎟 Queue Management")
    sidebar_button("⭐ Priority Queue")
    sidebar_button("♿ Senior / PWD Lane")
    sidebar_button("📁 Reports")
    sidebar_button("⚙ Settings")

    # =====================================================
    # MAIN CONTENT
    # =====================================================

    content = ctk.CTkFrame(
        window,
        fg_color=LIGHT_BG,
        corner_radius=0
    )

    content.pack(side="right", fill="both", expand=True)

    # =====================================================
    # HEADER
    # =====================================================

    header = ctk.CTkFrame(
        content,
        height=80,
        fg_color=WHITE,
        corner_radius=18,
        border_width=1,
        border_color=CARD_BORDER
    )

    header.pack(fill="x", padx=25, pady=20)

    title = ctk.CTkLabel(
        header,
        text="Queue Management",
        font=("Segoe UI", 30, "bold"),
        text_color=TEXT_DARK
    )

    title.place(x=30, y=18)

    subtitle = ctk.CTkLabel(
        header,
        text="Modern Banking Queue Operations",
        font=("Segoe UI", 14),
        text_color=GRAY_TEXT
    )

    subtitle.place(x=32, y=55)

    # =====================================================
    # TOP SECTION
    # =====================================================

    top_section = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    top_section.pack(fill="x", padx=25)

    # =====================================================
    # NOW SERVING CARD
    # =====================================================

    serving_card = ctk.CTkFrame(
        top_section,
        width=350,
        height=220,
        fg_color=WHITE,
        corner_radius=20,
        border_width=1,
        border_color=CARD_BORDER
    )

    serving_card.pack(side="left", padx=(0, 15))

    now_serving = ctk.CTkLabel(
        serving_card,
        text="NOW SERVING",
        font=("Segoe UI", 22),
        text_color=GRAY_TEXT
    )

    now_serving.pack(pady=(40, 5))

    serving_number = ctk.CTkLabel(
        serving_card,
        text="A-001",
        font=("Segoe UI", 65, "bold"),
        text_color=PRIMARY_RED
    )

    serving_number.pack()

    live_status = ctk.CTkLabel(
        serving_card,
        text="● LIVE QUEUE DISPLAY",
        font=("Segoe UI", 14, "bold"),
        text_color=SUCCESS
    )

    live_status.pack()

    # =====================================================
    # CUSTOMER FORM
    # =====================================================

    form_card = ctk.CTkFrame(
        top_section,
        fg_color=WHITE,
        corner_radius=20,
        border_width=1,
        border_color=CARD_BORDER
    )

    form_card.pack(side="right", fill="both", expand=True)

    form_title = ctk.CTkLabel(
        form_card,
        text="Generate Queue Number",
        font=("Segoe UI", 22, "bold"),
        text_color=TEXT_DARK
    )

    form_title.pack(anchor="w", padx=25, pady=20)

    # =====================================================
    # FORM ROW
    # =====================================================

    form_row = ctk.CTkFrame(
        form_card,
        fg_color="transparent"
    )

    form_row.pack(fill="x", padx=20)

    customer_entry = ctk.CTkEntry(
        form_row,
        placeholder_text="Customer Name",
        width=220,
        height=45,
        corner_radius=12
    )

    customer_entry.pack(side="left", padx=8)

    service_entry = ctk.CTkEntry(
        form_row,
        placeholder_text="Service Type",
        width=220,
        height=45,
        corner_radius=12
    )

    service_entry.pack(side="left", padx=8)

    priority_menu = ctk.CTkOptionMenu(
        form_row,
        values=["Normal", "Priority"],
        width=160,
        height=45,
        fg_color=PRIMARY_RED,
        button_color=DARK_RED,
        button_hover_color="#7F0016"
    )

    priority_menu.set("Normal")

    priority_menu.pack(side="left", padx=8)

    # =====================================================
    # ACTION BUTTONS
    # =====================================================

    button_frame = ctk.CTkFrame(
        form_card,
        fg_color="transparent"
    )

    button_frame.pack(fill="x", pady=25)

    def action_button(text, color, hover, command):

        btn = ctk.CTkButton(
            button_frame,
            text=text,
            width=190,
            height=48,
            corner_radius=14,
            fg_color=color,
            hover_color=hover,
            font=("Segoe UI", 14, "bold"),
            command=command
        )

        btn.pack(side="left", padx=10)

    action_button(
        "Generate Queue",
        PRIMARY_RED,
        DARK_RED,
        generate_queue
    )

    action_button(
        "Next Customer",
        SUCCESS,
        "#059669",
        next_customer
    )

    action_button(
        "Complete",
        "#111827",
        "#1F2937",
        complete_customer
    )

    # =====================================================
    # QUEUE TABLE SECTION
    # =====================================================

    queue_card = ctk.CTkFrame(
        content,
        fg_color=WHITE,
        corner_radius=20,
        border_width=1,
        border_color=CARD_BORDER
    )

    queue_card.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=25
    )

    queue_title = ctk.CTkLabel(
        queue_card,
        text="Waiting Queue List",
        font=("Segoe UI", 22, "bold"),
        text_color=TEXT_DARK
    )

    queue_title.pack(anchor="w", padx=25, pady=(20, 10))

    # =====================================================
    # SEARCH
    # =====================================================

    search_frame = ctk.CTkFrame(
        queue_card,
        fg_color="transparent"
    )

    search_frame.pack(fill="x", padx=20)

    search_entry = ctk.CTkEntry(
        search_frame,
        placeholder_text="Search Customer...",
        width=300,
        height=42,
        corner_radius=12
    )

    search_entry.pack(side="left", padx=5)

    search_btn = ctk.CTkButton(
        search_frame,
        text="Search",
        width=120,
        height=42,
        corner_radius=12,
        fg_color=PRIMARY_RED,
        hover_color=DARK_RED,
        command=search_queue
    )

    search_btn.pack(side="left", padx=5)

    refresh_btn = ctk.CTkButton(
        search_frame,
        text="Refresh",
        width=120,
        height=42,
        corner_radius=12,
        fg_color="#111827",
        hover_color="#1F2937",
        command=load_queues
    )

    refresh_btn.pack(side="left", padx=5)

    # =====================================================
    # QUEUE TABLE
    # =====================================================

    queue_table = ctk.CTkTextbox(
        queue_card,
        width=850,
        height=260,
        corner_radius=15,
        border_width=1,
        border_color=CARD_BORDER,
        font=("Consolas", 15),
        text_color=TEXT_DARK
    )

    queue_table.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    # =====================================================
    # INITIAL LOAD
    # =====================================================

    load_queues()
    load_current_serving()
    auto_refresh()


# =========================================================
# MAIN APPLICATION
# =========================================================

app = ctk.CTk()

app.geometry("450x250")
app.title("Bank Queue System")

open_btn = ctk.CTkButton(
    app,
    text="Open Queue Management System",
    width=280,
    height=55,
    corner_radius=14,
    fg_color=PRIMARY_RED,
    hover_color=DARK_RED,
    font=("Segoe UI", 15, "bold"),
    command=open_queue_window
)

open_btn.pack(expand=True)

app.mainloop()
