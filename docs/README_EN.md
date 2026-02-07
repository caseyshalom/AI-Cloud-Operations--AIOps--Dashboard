# 🚀 AI Cloud Operations (AIOps) Dashboard

![Status](https://img.shields.io/badge/Status-Active-success) ![Python](https://img.shields.io/badge/Python-3.9+-blue) ![Go](https://img.shields.io/badge/Go-1.21+-cyan) ![Terraform](https://img.shields.io/badge/IaC-Terraform-purple)

**A Next-Gen Dashboard for Real-time Monitoring & Intelligent Log Analysis.**

This project leverages the power of **Google Gemini AI** to detect errors in logs and provides a **Real-time Resource Monitor** using Go. Everything is wrapped in a beautiful, **Dark Mode** UI built with Tailwind CSS.

---

## ✨ Key Features

*   **🧠 AI-Powered Error Detection**: Upload your `.log` or `.txt` files, and let Gemini AI diagnose the issues and suggest fixes instantly.
*   **⚡ Real-Time Monitoring**: Live CPU and RAM usage tracking powered by a high-performance Go backend.
*   **🎨 Modern Dark UI**: A sleek, responsive dashboard designed for Ops teams, built with Tailwind CSS.
*   **🐳 Docker & Terraform Ready**: Deploy the entire stack with a single command using Infrastructure as Code.

---

## 📂 Architecture Overview

```mermaid
graph TD
    User[User / Ops Team] -->|View Dashboard| Frontend["Dashboard Web (HTML/JS)"]
    Frontend -->|Upload Logs| LogService["Python Flask + Gemini AI"]
    Frontend -->|Get Metrics| MonitorService["Go Gin + Gopsutil"]
    LogService -->|Analysis Request| Gemini["Google Gemini API"]
    MonitorService -->|Syscall| Host[Host System Resources]
```

### Component Details

| Service | Technology | Description |
| :--- | :--- | :--- |
| **Log Analyzer** | Python, Flask | Handles log uploads and communicates with Gemini AI. |
| **Resource Monitor** | Go, Gin | Exposes system metrics (CPU/RAM) via JSON API. |
| **Dashboard** | HTML, Tailwind, JS | The frontend interface for visualization. |
| **Infrastructure** | Terraform, Docker | Automates deployment of all services. |

---

## 🛠️ Getting Started

### Prerequisites

*   **Python 3.9+**
*   **Go 1.21+**
*   **Google Gemini API Key** ([Get it here](https://aistudio.google.com/app/apikey))

### 🚀 Manual Setup (Development)

Run each service in a separate terminal:

#### 1. 🐍 AI Log Analyzer (Python)
```bash
cd ai-log-analyzer
pip install -r requirements.txt
# Create .env file and add GEMINI_API_KEY=your_key
python app.py
```
*   **Running on:** `http://localhost:5000`
*   **Utility Script:** `python list_models.py` — Run this to list available Gemini models compatible with this tool.

#### 2. 🐹 Resource Monitor (Go)
```bash
cd resource-monitor
go mod tidy
go run main.go
```
*   **Running on:** `http://localhost:8080`

#### 3. 🌐 Web Dashboard
```bash
cd dashboard-web
python -m http.server 3000
```
*   **Access:** Open your browser and go to `http://localhost:3000`

---

## ☁️ Infrastructure Automation

Want to spin up everything at once? Use Terraform!

```bash
cd infrastructure
terraform init
terraform apply -auto-approve
```

> **Note:** This requires Docker Desktop to be running.

---

## 🤝 Contributing

Contributions are welcome! Please fork this repository and submit a pull request.

---