# 🌐 Port Hunter: Multi-Threaded Network Reconnaissance Tool

> *"Knowing your perimeter is the first step of defense."*

## 🚀 Overview
**Port Hunter** is a fast, multi-threaded network scanner written in Python. It is designed to perform **reconnaissance** on target systems by identifying open ports and active services.

In cybersecurity, "Port Scanning" is the equivalent of checking which doors and windows are unlocked in a building. This tool provides a digital map of the target's attack surface, helping security analysts identify potential entry points.

## 🧠 Core Concepts
* **Socket Programming:** Creates low-level network connections to probe TCP ports.
* **Multi-Threading:** Utilizes 100 concurrent threads to scan ports in parallel, making the process significantly faster than linear scanning.
* **Reconnaissance:** The first phase of Ethical Hacking (Footprinting).

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Networking:** `socket` library
* **Concurrency:** `threading` & `queue` modules
* **UI:** `colorama` for terminal visualization

## ⚙️ Installation & Usage

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/Port-Hunter.git](https://github.com/YOUR_USERNAME/Port-Hunter.git)
    cd Port-Hunter
    ```

2.  **Install Dependencies:**
    ```bash
    pip install colorama
    ```

3.  **Run the Scanner:**
    ```bash
    python main.py
    ```

4.  **Enter Target:**
    * You can enter a domain (e.g., `google.com`) or an IP address (e.g., `192.168.1.1`).

## 🔍 Understanding the Results
* **OPEN PORT:** Means a service (like a Web Server, Database, or FTP) is listening on that port.
    * *Note:* An open port is a necessity for communication, but it can become a vulnerability if the service running behind it is outdated or misconfigured.
* **CLOSED/FILTERED:** The port is not accepting connections or is blocked by a Firewall.

## 🔮 Future Roadmap (V2.0 Ideas)
* **Service Version Detection:** Banner grabbing to identify specific software versions (e.g., Apache 2.4 vs Nginx).
* **Full Range Scan:** Option to scan all 65,535 ports.
* **Result Export:** Save scan results to `.json` or `.txt` files for reporting.

## ⚖️ Disclaimer
This tool is intended for **educational purposes and authorized security auditing only**. Scanning networks without permission is illegal and unethical. The developer is not responsible for misuse.

---
*Developed by [Eda] - Cybersecurity Enthusiast*