
import streamlit as st
import psutil
import sqlite3
import time
import os
import csv
import io

from datetime import datetime
from html import escape


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="System Resource Monitor",
    page_icon="💻",
    layout="wide"
)

st.title("💻 SYSTEM RESOURCE MONITOR")

st.markdown(
    "Monitor CPU, Memory, Disk and Network "
    "utilization in real time."
)


# ==========================================
# 2. DATABASE CONFIGURATION
# ==========================================

DB_NAME = "resource_history.db"


def create_database():

    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS resource_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            cpu REAL,
            memory REAL,
            disk_read REAL,
            disk_write REAL,
            upload_speed REAL,
            download_speed REAL
        )
    """)

    conn.commit()
    conn.close()


# ==========================================
# 3. SAVE HISTORICAL DATA
# ==========================================

def save_data(
    cpu,
    memory,
    disk_read,
    disk_write,
    upload_speed,
    download_speed
):

    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        INSERT INTO resource_logs (
            timestamp,
            cpu,
            memory,
            disk_read,
            disk_write,
            upload_speed,
            download_speed
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        cpu,
        memory,
        disk_read,
        disk_write,
        upload_speed,
        download_speed
    ))

    conn.commit()
    conn.close()


# ==========================================
# 4. GET HISTORICAL DATA
# ==========================================

def get_history():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.execute("""
        SELECT
            timestamp,
            cpu,
            memory,
            disk_read,
            disk_write,
            upload_speed,
            download_speed
        FROM resource_logs
        ORDER BY id
    """)

    history = cursor.fetchall()

    conn.close()

    return history


def render_history_chart(title, series, y_axis_label, fixed_max=None):

    st.subheader(title)

    chart_series = [
        (label, values[-60:], color)
        for label, values, color in series
    ]

    sample_count = max(
        (len(values) for _, values, _ in chart_series),
        default=0
    )

    chart_max = fixed_max or max(
        (max(values, default=0) for _, values, _ in chart_series),
        default=1
    )
    chart_max = max(chart_max, 1)

    bars = []
    for sample_index in range(sample_count):
        bars.append(
            '<div style="display:flex;flex:1;min-width:2px;gap:1px;'
            'height:100%;align-items:flex-end">'
        )
        for label, values, color in chart_series:
            value = values[sample_index]
            height = min(max(value / chart_max * 100, 0), 100)
            bars.append(
                f'<span title="{label}: {value:.2f}" '
                f'style="display:block;flex:1;min-width:1px;'
                f'height:{height:.2f}%;background:{color}"></span>'
            )
        bars.append('</div>')

    legend = ''.join(
        f'<span style="color:{color};margin-right:16px">&#9632; {label}</span>'
        for label, _, color in chart_series
    )

    st.markdown(
        '<div style="height:180px;display:flex;align-items:stretch;'
        'gap:2px;border-bottom:1px solid #d8dfdf">'
        + ''.join(bars)
        + '</div>'
        + f'<div style="padding-top:8px">{legend}</div>',
        unsafe_allow_html=True
    )
    st.caption(
        f"Scale: 0 to {chart_max:.1f} {y_axis_label}; "
        f"latest {sample_count} readings."
    )


# ==========================================
# 5. CREATE DATABASE
# ==========================================

@st.fragment(run_every=2)
def render_dashboard():
    create_database()


    # 7. CPU MONITORING
    # ==========================================

    cpu_usage = psutil.cpu_percent(interval=0.2)

    cpu_cores = psutil.cpu_count(logical=True)

    cpu_available = 100 - cpu_usage


    # ==========================================
    # 8. MEMORY MONITORING
    # ==========================================

    memory = psutil.virtual_memory()

    total_ram = memory.total / (1024 ** 3)

    used_ram = memory.used / (1024 ** 3)

    available_ram = memory.available / (1024 ** 3)

    memory_usage = memory.percent


    # ==========================================
    # 9. DISK MONITORING
    # ==========================================

    if os.name == "nt":

        system_drive = os.environ.get(
            "SystemDrive",
            "C:"
        )

        disk_path = system_drive + "\\"

    else:

        disk_path = "/"


    disk = psutil.disk_usage(disk_path)

    total_disk = disk.total / (1024 ** 3)

    used_disk = disk.used / (1024 ** 3)

    free_disk = disk.free / (1024 ** 3)

    disk_usage = disk.percent


    # ==========================================
    # 10. DISK I/O MONITORING
    # ==========================================

    disk_io = psutil.disk_io_counters()

    current_disk_read = (
        disk_io.read_bytes if disk_io else 0
    )

    current_disk_write = (
        disk_io.write_bytes if disk_io else 0
    )


    # ==========================================
    # 11. NETWORK MONITORING
    # ==========================================

    network = psutil.net_io_counters()

    current_upload = network.bytes_sent

    current_download = network.bytes_recv


    # ==========================================
    # 12. CALCULATE SPEEDS
    # ==========================================

    now = time.time()


    if "previous_data" not in st.session_state:

        st.session_state.previous_data = {

            "time": now,

            "disk_read": current_disk_read,

            "disk_write": current_disk_write,

            "upload": current_upload,

            "download": current_download

        }


    previous = st.session_state.previous_data

    elapsed = max(
        now - previous["time"],
        0.001
    )


    disk_read_speed = max(
        0,
        current_disk_read - previous["disk_read"]
    ) / elapsed / (1024 ** 2)


    disk_write_speed = max(
        0,
        current_disk_write - previous["disk_write"]
    ) / elapsed / (1024 ** 2)


    upload_speed = max(
        0,
        current_upload - previous["upload"]
    ) / elapsed / 1024


    download_speed = max(
        0,
        current_download - previous["download"]
    ) / elapsed / 1024


    st.session_state.previous_data = {

        "time": now,

        "disk_read": current_disk_read,

        "disk_write": current_disk_write,

        "upload": current_upload,

        "download": current_download

    }


    # ==========================================
    # 13. SAVE RESOURCE INFORMATION
    # ==========================================

    save_data(

        cpu_usage,

        memory_usage,

        disk_read_speed,

        disk_write_speed,

        upload_speed,

        download_speed

    )


    # ==========================================
    # 14. SYSTEM INFORMATION
    # ==========================================

    st.header("System Information")

    col1, col2, col3 = st.columns(3)


    col1.metric(
        "Operating System",
        os.name
    )


    col2.metric(
        "CPU Cores",
        cpu_cores
    )


    col3.metric(
        "CPU Usage",
        f"{cpu_usage:.2f}%"
    )


    # ==========================================
    # 15. CPU AND MEMORY DASHBOARD
    # ==========================================

    st.header("CPU and Memory Utilization")

    col1, col2 = st.columns(2)


    with col1:

        st.subheader("CPU Usage")

        st.metric(
            "CPU Utilization",
            f"{cpu_usage:.2f}%"
        )

        st.progress(
            min(cpu_usage / 100, 1.0)
        )

        st.write(
            f"Available CPU Capacity: {cpu_available:.2f}%"
        )


    with col2:

        st.subheader("Memory Usage")

        st.metric(
            "RAM Utilization",
            f"{memory_usage:.2f}%"
        )

        st.progress(
            min(memory_usage / 100, 1.0)
        )

        st.write(
            f"Total RAM: {total_ram:.2f} GB"
        )

        st.write(
            f"Used RAM: {used_ram:.2f} GB"
        )

        st.write(
            f"Available RAM: {available_ram:.2f} GB"
        )


    # ==========================================
    # 16. DISK INFORMATION
    # ==========================================

    st.header("Disk Utilization")

    col1, col2, col3 = st.columns(3)


    col1.metric(
        "Total Disk",
        f"{total_disk:.2f} GB"
    )


    col2.metric(
        "Used Disk",
        f"{used_disk:.2f} GB"
    )


    col3.metric(
        "Free Disk",
        f"{free_disk:.2f} GB"
    )


    st.progress(
        min(disk_usage / 100, 1.0)
    )


    st.write(
        f"Disk Usage: {disk_usage:.2f}%"
    )


    # ==========================================
    # 17. DISK I/O INFORMATION
    # ==========================================

    st.header("Disk I/O Monitoring")

    col1, col2 = st.columns(2)


    col1.metric(
        "Disk Read Speed",
        f"{disk_read_speed:.3f} MB/s"
    )


    col2.metric(
        "Disk Write Speed",
        f"{disk_write_speed:.3f} MB/s"
    )


    # ==========================================
    # 18. NETWORK INFORMATION
    # ==========================================

    st.header("Network Monitoring")

    col1, col2 = st.columns(2)


    col1.metric(
        "Upload Speed",
        f"{upload_speed:.2f} KB/s"
    )


    col2.metric(
        "Download Speed",
        f"{download_speed:.2f} KB/s"
    )


    st.write(
        f"Total Uploaded: "
        f"{current_upload / (1024 ** 2):.2f} MB"
    )


    st.write(
        f"Total Downloaded: "
        f"{current_download / (1024 ** 2):.2f} MB"
    )


    # ==========================================
    # 19. HISTORICAL RESOURCE USAGE
    # ==========================================

    st.header("Historical Resource Usage")

    history = get_history()


    if history:

        cpu_values = [
            row[1] for row in history
        ]

        memory_values = [
            row[2] for row in history
        ]

        disk_read_values = [
            row[3] for row in history
        ]

        disk_write_values = [
            row[4] for row in history
        ]

        upload_values = [
            row[5] for row in history
        ]

        download_values = [
            row[6] for row in history
        ]


        # ======================================
        # 20. CPU HISTORY GRAPH
        # ======================================

        render_history_chart(
            "CPU Utilization History",
            [("CPU Usage", cpu_values, "#167d78")],
            "Utilization (%)",
            fixed_max=100
        )


        # ======================================
        # 21. MEMORY HISTORY GRAPH
        # ======================================

        render_history_chart(
            "Memory Utilization History",
            [("Memory Usage", memory_values, "#c15b3e")],
            "Utilization (%)",
            fixed_max=100
        )


        # ======================================
        # 22. DISK I/O HISTORY GRAPH
        # ======================================

        render_history_chart(
            "Disk Read and Write History",
            [
                ("Disk Read", disk_read_values, "#167d78"),
                ("Disk Write", disk_write_values, "#4777a8")
            ],
            "Speed (MB/s)"
        )


        # ======================================
        # 23. NETWORK HISTORY GRAPH
        # ======================================

        render_history_chart(
            "Network Upload and Download History",
            [
                ("Upload", upload_values, "#c15b3e"),
                ("Download", download_values, "#4777a8")
            ],
            "Speed (KB/s)"
        )


        # ======================================
        # 24. HISTORICAL DATA TABLE
        # ======================================

        st.header("Resource History Table")
        st.caption("Latest 20 readings, newest first.")

        table_headers = (
            "Timestamp",
            "CPU (%)",
            "RAM (%)",
            "Disk Read (MB/s)",
            "Disk Write (MB/s)",
            "Upload (KB/s)",
            "Download (KB/s)"
        )
        table_head = "".join(
            '<th style="position:sticky;top:0;background:#245b53;color:#fff;'
            'padding:10px 12px;text-align:left;white-space:nowrap;'
            'border-bottom:2px solid #167d78">'
            f'{escape(header)}</th>'
            for header in table_headers
        )

        table_rows = []
        for row_index, row in enumerate(reversed(history[-20:])):
            background = (
                "rgba(22,125,120,0.16)" if row_index == 0
                else "rgba(100,120,115,0.10)" if row_index % 2
                else "rgba(100,120,115,0.04)"
            )
            values = (
                escape(row[0]),
                f"{row[1]:.1f}%",
                f"{row[2]:.1f}%",
                f"{row[3]:.2f}",
                f"{row[4]:.2f}",
                f"{row[5]:.2f}",
                f"{row[6]:.2f}"
            )
            cells = "".join(
                '<td style="padding:10px 12px;white-space:nowrap;'
                'color:var(--text-color);'
                'border-bottom:1px solid rgba(120,140,135,0.24);'
                f'text-align:{"left" if column_index == 0 else "right"}">'
                f'{value}</td>'
                for column_index, value in enumerate(values)
            )
            newest_marker = (
                'border-left:3px solid #167d78;'
                if row_index == 0 else ''
            )
            table_rows.append(
                f'<tr style="background:{background};{newest_marker}">'
                f'{cells}</tr>'
            )

        st.markdown(
            '<div style="overflow-x:auto;border:1px solid '
            'rgba(120,140,135,0.35);border-radius:4px;'
            'background:var(--background-color)">'
            '<table style="width:100%;min-width:820px;'
            'border-collapse:collapse;font-size:13px">'
            f'<thead><tr>{table_head}</tr></thead>'
            f'<tbody>{"".join(table_rows)}</tbody>'
            '</table></div>',
            unsafe_allow_html=True
        )


        # ======================================
        # 25. DOWNLOAD HISTORICAL DATA
        # ======================================

        st.subheader("Download Historical Data")

        output = io.StringIO()

        writer = csv.writer(output)

        writer.writerow([

            "Timestamp",

            "CPU Usage (%)",

            "Memory Usage (%)",

            "Disk Read (MB/s)",

            "Disk Write (MB/s)",

            "Upload (KB/s)",

            "Download (KB/s)"

        ])

        writer.writerows(history)

        st.download_button(

            label="Download Historical Data (CSV)",

            data=output.getvalue(),

            file_name="resource_history.csv",

            mime="text/csv"

        )


    else:

        st.info(
            "Waiting for resource history..."
        )


    # ==========================================
    # 26. FOOTER
    # ==========================================

    st.divider()

    st.caption(
        "System Resource Monitor | OS Mini Project"
    )

    st.caption(
        "Developed using Python, Streamlit, "
        "Psutil and SQLite."
    )

render_dashboard()
