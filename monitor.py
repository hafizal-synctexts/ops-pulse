import os
import smtplib
import mysql.connector
from email.mime.text import MIMEText
from datetime import datetime

# --- CONFIGURATION ---
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'password',
    'database': 'mysql'
}

# Thresholds
DISK_THRESHOLD = 80  # Percent
LOAD_THRESHOLD = 5.0 # System load average

def check_db_health():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Check uptime
        cursor.execute("SHOW GLOBAL STATUS LIKE 'Uptime'")
        uptime = cursor.fetchone()[1]
        
        # Check threads
        cursor.execute("SHOW GLOBAL STATUS LIKE 'Threads_connected'")
        threads = cursor.fetchone()[1]
        
        print(f"[{datetime.now()}] DB Health: OK | Uptime: {uptime}s | Connections: {threads}")
        conn.close()
        return True, "Health OK"
    except Exception as e:
        print(f"[{datetime.now()}] DB Health: CRITICAL | Error: {str(e)}")
        return False, str(e)

def check_disk_space():
    # Simple shell command to check disk (Linux/Mac)
    st = os.statvfs('/')
    free = (st.f_bavail * st.f_frsize) / (st.f_blocks * st.f_frsize)
    used_percent = (1 - free) * 100
    
    if used_percent > DISK_THRESHOLD:
        return False, f"Disk Usage High: {used_percent:.2f}%"
    return True, f"Disk Usage: {used_percent:.2f}%"

def main():
    db_status, db_msg = check_db_health()
    disk_status, disk_msg = check_disk_space()
    
    if not db_status or not disk_status:
        print("ALERT: Sending notification...")
        # Add notification logic here (Email/Slack/Telegram)

if __name__ == "__main__":
    main()
