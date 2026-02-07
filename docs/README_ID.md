# 🚀 Dashboard Operasi Cloud AI (AIOps)

![Status](https://img.shields.io/badge/Status-Aktif-success) ![Python](https://img.shields.io/badge/Python-3.9+-blue) ![Go](https://img.shields.io/badge/Go-1.21+-cyan) ![Terraform](https://img.shields.io/badge/IaC-Terraform-purple)

**Dashboard Generasi Baru untuk Pemantauan Real-time & Analisis Log Cerdas.**

Proyek ini memanfaatkan kekuatan **Google Gemini AI** untuk mendeteksi kesalahan dalam log sistem Anda dan menyediakan **Monitor Sumber Daya Real-time** menggunakan Go. Semuanya dibungkus dalam tampilan **Dark Mode** yang indah menggunakan Tailwind CSS.

---

## ✨ Fitur Unggulan

*   **🧠 Deteksi Error Berbasis AI**: Unggah file `.log` atau `.txt` Anda, dan biarkan Gemini AI mendiagnosa masalah serta memberikan saran perbaikan secara instan.
*   **⚡ Pemantauan Real-Time**: Pelacakan penggunaan CPU dan RAM secara langsung, didukung oleh backend Go yang berkinerja tinggi.
*   **🎨 UI Modern (Dark Mode)**: Dashboard responsif yang dirancang untuk kenyamanan mata tim Operasional, dibangun dengan Tailwind CSS.
*   **🐳 Siap untuk Docker & Terraform**: Deploy seluruh stack aplikasi hanya dengan satu perintah menggunakan *Infrastructure as Code*.

---

## 📂 Gambaran Arsitektur
```mermaid
graph TD
    User[User / Ops Team] -->|Lihat Dashboard| Frontend["Dashboard Web (HTML/JS)"]
    Frontend -->|Upload Log| LogService["Python Flask + Gemini AI"]
    Frontend -->|Ambil Metrik| MonitorService["Go Gin + Gopsutil"]
    LogService -->|Request Analisis| Gemini["Google Gemini API"]
    MonitorService -->|Syscall| Host[Resource Sistem Host]
```

### Detail Komponen

| Layanan | Teknologi | Deskripsi |
| :--- | :--- | :--- |
| **Log Analyzer** | Python, Flask | Menangani upload log dan komunikasi dengan Gemini AI. |
| **Resource Monitor** | Go, Gin | Menyediakan metrik sistem (CPU/RAM) via JSON API. |
| **Dashboard** | HTML, Tailwind, JS | Antarmuka frontend untuk visualisasi. |
| **Infrastructure** | Terraform, Docker | Mengotomasi deployment semua layanan. |

---

## 🛠️ Cara Memulai

### Prasyarat

*   **Python 3.9+**
*   **Go 1.21+**
*   **Google Gemini API Key** ([Dapatkan di sini](https://aistudio.google.com/app/apikey))

### 🚀 Setup Manual (Environment Dev)

Jalankan setiap layanan di terminal terpisah:

#### 1. 🐍 AI Log Analyzer (Python)
```bash
cd ai-log-analyzer
pip install -r requirements.txt
# Buat file .env dan tambahkan GEMINI_API_KEY=kunci_anda
python app.py
```
*   **Berjalan di:** `http://localhost:5000`
*   **Skrip Utilitas:** `python list_models.py` — Jalankan ini untuk melihat daftar model Gemini yang tersedia dan kompatibel.

#### 2. 🐹 Resource Monitor (Go)
```bash
cd resource-monitor
go mod tidy
go run main.go
```
*   **Berjalan di:** `http://localhost:8080`

#### 3. 🌐 Web Dashboard
```bash
cd dashboard-web
python -m http.server 3000
```
*   **Akses:** Buka browser Anda dan kunjungi `http://localhost:3000`

---

## ☁️ Otomasi Infrastruktur

Ingin menjalankan semuanya sekaligus? Gunakan Terraform!

```bash
cd infrastructure
terraform init
terraform apply -auto-approve
```

> **Catatan:** Pastikan Docker Desktop sudah berjalan sebelum menjalankan perintah ini.

---

## 🤝 Kontribusi

Kontribusi sangat diterima! Silakan fork repositori ini dan kirimkan pull request.

---
