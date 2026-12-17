# 💻 System Resource Monitor

A real-time system monitoring dashboard built using **Python, Streamlit, Psutil, and SQLite**. It monitors CPU utilization, memory usage, disk activity, and network performance through an interactive web-based dashboard.

## 🚀 Project Overview

The System Resource Monitor provides real-time information about system performance and resource utilization. It helps users monitor hardware resource usage, visualize historical performance, and download monitoring records for further analysis.

## ✨ Features

- **CPU Monitoring:** Displays CPU utilization, available capacity, and number of CPU cores.
- **Memory Monitoring:** Tracks total RAM, used RAM, available RAM, and memory utilization.
- **Disk Monitoring:** Displays total, used, and free disk space.
- **Disk I/O Monitoring:** Measures disk read and write speeds.
- **Network Monitoring:** Tracks upload and download speeds and total data transferred.
- **Historical Monitoring:** Stores resource usage readings using SQLite.
- **Performance Visualization:** Displays historical CPU, memory, disk, and network usage graphs.
- **Resource History Table:** Displays previously collected monitoring records.
- **CSV Export:** Allows users to download historical resource data.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web dashboard |
| Psutil | System resource monitoring |
| SQLite | Historical data storage |
| CSV | Exporting monitoring records |

## 📂 Project Structure

```text
System-Resource-Monitor/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/thaslimaan6-tech/System-Resource-Monitor.git
```

### 2. Navigate to the project folder

```bash
cd System-Resource-Monitor
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows
