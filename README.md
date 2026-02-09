# 🛠️ AIOps Dashboard: Dokumentasi Teknis & Arsitektur

Selamat datang di dokumentasi teknis proyek **AI Cloud Operations (AIOps) Dashboard**. Proyek ini adalah sistem pemantauan sumber daya real-time yang terintegrasi dengan kecerdasan buatan (Google Gemini AI) untuk menganalisis log sistem secara otomatis.

---

## 🏗️ Arsitektur & Alur Integrasi

Program ini bekerja dengan mengintegrasikan tiga layanan utama yang berkomunikasi satu sama lain melalui protokol HTTP/JSON.

### Diagram Alur Kerja
```mermaid
graph TD
    subgraph "Frontend"
        Dashboard["dashboard-web (HTML/CSS/JS)"]
    end

    subgraph "Backends"
        LogAnalyzer["ai-log-analyzer (Python/Flask)"]
        ResMonitor["resource-monitor (Go/Gin)"]
    end

    subgraph "External & System"
        Gemini["Google Gemini AI API"]
        OS["Operating System (Metrics)"]
    end

    Dashboard -->|1. Fetch Metrics| ResMonitor
    Dashboard -->|2. Upload Logs| LogAnalyzer
    ResMonitor -->|Fetch Stats| OS
    LogAnalyzer -->|AI Analysis| Gemini
    LogAnalyzer -.->|Response| Dashboard
    ResMonitor -.->|JSON Stats| Dashboard
```

---

## 📂 Struktur Direktori dan Komponen

Berikut adalah penjelasan detail mengenai setiap direktori dan peran spesifik dari file-file di dalamnya:

### 1. `ai-log-analyzer/` (Logika AI & Backend Python)
Berfungsi sebagai jembatan antara dashboard dan Google Gemini AI.
*   **`app.py` (Python & Flask)**: 
    *   **Backend API**: Menerima unggahan file log dari frontend.
    *   **Integrasi AI**: Mengirim konten log ke Google Gemini API untuk dianalisis.
    *   **Fallback UI**: Berisi template HTML internal untuk pengujian fitur analisis log secara mandiri (standalone).
*   **`list_models.py` (Python)**: Skrip utilitas untuk memverifikasi lisensi dan daftar model Gemini yang tersedia yang bisa digunakan oleh aplikasi.

### 2. `resource-monitor/` (Backend Go)
Backend berperforma tinggi yang fokus pada pengambilan data sistem.
*   **`main.go` (Go & Gin)**:
    *   **High Performance**: Mengambil metrik CPU dan RAM langsung dari sistem operasi menggunakan library `gopsutil`.
    *   **Real-time API**: Menyediakan endpoint `/metrics` yang dipanggil secara berkala oleh dashboard.
*   **`go.mod` (Go Module)**:
    *   **Dependency Management**: Mendefinisikan modul proyek dan daftar pustaka pendukung (seperti `Gin` untuk web server dan `gopsutil` untuk mengambil data sistem). 
    *   **Versi Kontrol**: Memastikan versi bahasa Go yang digunakan serta versi library yang tepat agar program berjalan stabil.

### 3. `dashboard-web/` (Frontend Antarmuka)
Wajah dari aplikasi di mana pengguna berinteraksi.
*   **`index.html` (HTML)**: Struktur utama dashboard menggunakan Tailwind CSS untuk desain modern dark-mode.
*   **`style.css` (CSS)**: Kustomisasi gaya tambahan di luar utilitas Tailwind.
*   **`script.js` (JavaScript)**: 
    *   **Integrator**: Bertanggung jawab melakukan *polling* (pengambilan data berkala) ke `main.go` dan mengirim file ke `app.py`.
    *   **Dynamic UI**: Memperbarui grafik bar dan log sistem di layar tanpa perlu memuat ulang halaman.

### 4. `infrastructure/` (Otomasi Deployment)
Bagian yang menangani penyediaan sumber daya secara otomatis.
*   **`main.tf` (Terraform)**:
    *   **Infrastructure as Code (IaC)**: Mendefinisikan bagaimana seluruh stack (Python, Go, Web) dibungkus ke dalam container Docker dan dijalankan secara terkoordinasi.

---

## 🔗 Bagaimana Mereka Terhubung?

1.  **Start-up**: Saat program dijalankan (via Docker/Terraform atau Manual), ketiga layanan (Go, Python, Web) hidup di port yang berbeda (8080, 5000, 3000).
2.  **Monitoring**: Browser (`script.js`) meminta data ke Go (`main.go`) setiap 3 detik. Data CPU/RAM dikirim dalam format JSON, lalu JS akan mengubah lebar bar di HTML (`index.html`).
3.  **Analisis AI**: Saat pengguna mengunggah file di web, JS mengirimkan file tersebut ke Python (`app.py`). Python meneruskannya ke Gemini AI, mendapatkan hasil analisis teks, dan mengirimkannya kembali ke web untuk ditampilkan.

---

## 🚀 Cara Menjalankan (Git Clone)

Jika Anda ingin mencoba proyek ini melalui `git clone`, ikuti langkah berikut:

### Kloning Repositori
```bash
git clone https://github.com/caseyshalom/AI-Cloud-Operations--AIOps--Dashboard
cd AI-Cloud-Operations--AIOps--Dashboard
```

