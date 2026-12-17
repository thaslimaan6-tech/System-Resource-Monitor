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
<img width="904" height="420" alt="image" src="https://github.com/user-attachments/assets/d5e45fdc-3948-495c-890c-5790c50724a1" />
<img width="866" height="412" alt="image" src="https://github.com/user-attachments/assets/3debf3de-3cd2-4a6b-a5c6-114747f501a4" />

6. Historical Resource Usage
<img width="923" height="432" alt="image" src="https://github.com/user-attachments/assets/2348d2b8-8df3-4672-b444-fa712e470103" />
<img width="887" height="383" alt="image" src="https://github.com/user-attachments/assets/790313b7-e382-4180-ad6f-8ebe4e962e2e" />

7. Resource History Table
8. Historical Data Download
<img width="914" height="422" alt="image" src="https://github.com/user-attachments/assets/aa4fbd6b-2c64-42b5-9d27-818069d94190" />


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
