# =========================================================
# REPORTS MODULE
# Banking Queue Management System
# =========================================================

import sqlite3
import pandas as pd
import os
from tkinter import messagebox
from datetime import datetime

# =========================================================
# CREATE EXPORT FOLDER
# =========================================================

os.makedirs("exports", exist_ok=True)

# =========================================================
# EXPORT REPORT
# =========================================================

def export_report():

    try:

        conn = sqlite3.connect("database/bank.db")

        query = """
        SELECT
            queue_no AS 'Queue Number',
            customer_name AS 'Customer Name',
            service_type AS 'Service Type',
            priority AS 'Priority Lane',
            status AS 'Queue Status'
        FROM queues
        """

        df = pd.read_sql_query(query, conn)

        conn.close()

        

        date_now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        csv_file = f"exports/queue_report_{date_now}.csv"



        df.to_csv(csv_file, index=False)

        messagebox.showinfo(
            "Export Successful",
            f"Report saved successfully.\n\n{csv_file}"
        )

    except Exception as e:

        messagebox.showerror(
            "Export Error",
            str(e)
        )