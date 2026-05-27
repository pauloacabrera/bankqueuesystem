# =========================================================
# ANALYTICS MODULE
# Banking Queue Management System
# =========================================================

import sqlite3

# =========================================================
# GET DASHBOARD STATS
# =========================================================

def get_dashboard_stats():

    try:

        conn = sqlite3.connect("database/bank.db")

        cursor = conn.cursor()

        # =============================================
        # TOTAL CUSTOMERS
        # =============================================

        cursor.execute("""
        SELECT COUNT(*)
        FROM queues
        """)

        total_customers = cursor.fetchone()[0]

        # =============================================
        # WAITING CUSTOMERS
        # =============================================

        cursor.execute("""
        SELECT COUNT(*)
        FROM queues
        WHERE status='Waiting'
        """)

        waiting_customers = cursor.fetchone()[0]

        # =============================================
        # SERVED CUSTOMERS
        # =============================================

        cursor.execute("""
        SELECT COUNT(*)
        FROM queues
        WHERE status='Completed'
        """)

        served_customers = cursor.fetchone()[0]

        conn.close()

        return (
            total_customers,
            waiting_customers,
            served_customers
        )

    except:

        return (0, 0, 0)