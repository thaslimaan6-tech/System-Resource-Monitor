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

**Windows:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

### 7. Open in your browser

```text
http://localhost:8501
```

## 📊 Dashboard Modules

1. System Information
2. CPU and Memory Utilization
3. Disk Utilization
4. Disk I/O Monitoring
5. Network Monitoring
6. Historical Resource Usage
7. Resource History Table
8. Historical Data Download

## 💡 Project Outcomes

- Provides real-time visibility into system resource utilization.
- Helps identify high CPU and memory consumption.
- Tracks disk and network activity.
- Maintains historical resource usage records.
- Provides downloadable reports for performance analysis.

## ⚠️ Deployment Note

When hosted on Streamlit Community Cloud, system resource readings represent the hosting environment rather than the user's personal computer.

## 👩‍💻 Author

**Shaik Asliman Thaslimaan**

GitHub: [thaslimaan6-tech](https://github.com/thaslimaan6-tech)

---

⭐ If you find this project useful, consider giving the repository a star!
