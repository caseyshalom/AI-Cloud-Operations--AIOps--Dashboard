import os
from flask import Flask, request, jsonify, Response
from flask_cors import CORS
from dotenv import load_dotenv
import google.generativeai as genai

# 1. Load Environment Variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# 2. Konfigurasi Gemini AI
API_KEY = os.getenv("GEMINI_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel('models/gemini-2.5-flash')
else:
    model = None
    print("WARNING: GEMINI_API_KEY tidak ditemukan di file .env")

# 3. HTML Template (Tanpa f-string untuk menghindari error kurung kurawal)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Log Analyzer</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f4f9; color: #333; margin: 0; padding: 20px; }
        .container { max-width: 800px; margin: 0 auto; background: #fff; padding: 30px; border-radius: 12px; box-shadow: 0 4px 20px rgba(0,0,0,0.08); }
        h1 { text-align: center; color: #2c3e50; margin-bottom: 30px; }
        
        .upload-section { 
            display: flex; flex-direction: column; align-items: center; 
            border: 2px dashed #3498db; padding: 40px; border-radius: 10px; 
            background-color: #f8fbff; transition: 0.3s;
        }
        .upload-section:hover { border-color: #2980b9; background-color: #f0f7ff; }
        
        input[type="file"] { margin-bottom: 20px; }
        
        button { 
            background-color: #3498db; color: white; border: none; 
            padding: 12px 30px; border-radius: 6px; cursor: pointer; 
            font-size: 16px; font-weight: 600; transition: 0.3s; 
        }
        button:hover { background-color: #2980b9; transform: translateY(-1px); }
        button:disabled { background-color: #bdc3c7; cursor: not-allowed; }
        
        .result { 
            margin-top: 30px; padding: 20px; background: #ffffff; 
            border: 1px solid #e0e0e0; border-radius: 8px; 
            white-space: pre-wrap; line-height: 1.6; display: none;
        }
        .loading { text-align: center; display: none; margin-top: 20px; font-style: italic; color: #7f8c8d; }
        .error-text { color: #e74c3c; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔍 AI Log Analyzer</h1>
        <form id="uploadForm">
            <div class="upload-section">
                <input type="file" id="fileInput" name="file" accept=".txt,.log" required>
                <button type="submit" id="submitBtn">Analisis Log Sekarang</button>
            </div>
        </form>
        
        <div id="loading" class="loading">⏳ Sedang menganalisis log dengan Gemini AI...</div>
        <div id="result" class="result"></div>
    </div>

    <script>
        const form = document.getElementById('uploadForm');
        const resultDiv = document.getElementById('result');
        const loadingDiv = document.getElementById('loading');
        const btn = document.getElementById('submitBtn');

        form.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            resultDiv.style.display = 'none';
            loadingDiv.style.display = 'block';
            btn.disabled = true;

            try {
                const response = await fetch('/analyze', {
                    method: 'POST',
                    body: formData
                });
                
                const data = await response.json();
                loadingDiv.style.display = 'none';
                resultDiv.style.display = 'block';
                btn.disabled = false;

                if (data.error) {
                    resultDiv.innerHTML = `<p class="error-text">❌ Error: ${data.error}</p>`;
                } else {
                    // Sederhana: ubah markdown **teks** menjadi bold
                    let formattedText = data.analysis
                        .replace(/\\*\\*(.*?)\\*\\*/g, '<strong>$1</strong>')
                        .replace(/\\n/g, '<br>');
                    resultDiv.innerHTML = `<h3>Hasil Analisis:</h3><hr>${formattedText}`;
                }
            } catch (err) {
                loadingDiv.style.display = 'none';
                resultDiv.style.display = 'block';
                btn.disabled = false;
                resultDiv.innerHTML = `<p class="error-text">❌ Gagal terhubung ke server.</p>`;
            }
        });
    </script>
</body>
</html>
"""

# 4. Routes
@app.route('/')
def index():
    # Kirim HTML murni agar CSS {} tidak bentrok dengan Flask Jinja
    return Response(HTML_TEMPLATE, mimetype='text/html')

@app.route('/analyze', methods=['POST'])
def analyze_log():
    if 'file' not in request.files:
        return jsonify({"error": "File tidak ditemukan dalam request"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "Tidak ada file yang dipilih"}), 400
    
    if file and (file.filename.endswith('.txt') or file.filename.endswith('.log')):
        try:
            content = file.read().decode('utf-8')
            
            # Batasi konten (misal 10rb karakter) agar tidak kena limit token
            if len(content) > 10000:
                content = content[:10000] + "\n...[KONTEN DIPOTONG KARENA TERLALU PANJANG]..."

            if not model:
                 return jsonify({"error": "Model AI belum siap. Pastikan API Key benar."}), 500

            prompt = (
                "Berperanlah sebagai Senior DevOps Engineer. Analisis log berikut:\n"
                "1. Identifikasi error atau warning yang kritis.\n"
                "2. Jelaskan penyebab masalah tersebut.\n"
                "3. Berikan langkah perbaikan (troubleshooting steps) yang jelas.\n\n"
                f"Log Content:\n{content}"
            )
            
            response = model.generate_content(prompt)
            return jsonify({"analysis": response.text})
            
        except Exception as e:
            return jsonify({"error": str(e)}), 500
    else:
        return jsonify({"error": "Format file tidak didukung. Gunakan .txt atau .log"}), 400

# 5. Run Server
if __name__ == '__main__':
    print("\n" + "="*40)
    print("🚀 Server Log Analyzer Ready!")
    print("📍 Buka: http://127.0.0.1:5000")
    print("="*40 + "\n")
    app.run(debug=True, port=5000)