const CPU_API_URL = 'http://localhost:8080/metrics'; // Changed to 8080 as per Go default
const LOG_API_URL = 'http://localhost:5000/analyze';

// --- Resource Monitor Logic ---
async function fetchMetrics() {
    try {
        const response = await fetch(CPU_API_URL);
        if (!response.ok) throw new Error('Network response was not ok');
        const data = await response.json();

        // Update CPU
        const cpuVal = data.cpu_percent.toFixed(1);
        document.getElementById('cpu-text').innerText = cpuVal + '%';
        document.getElementById('cpu-bar').style.width = cpuVal + '%';

        // Update RAM
        const ramUsed = (data.ram_usage.used / 1073741824).toFixed(1); // GB
        const ramTotal = (data.ram_usage.total / 1073741824).toFixed(1); // GB
        const ramPercent = data.ram_usage.used_percent.toFixed(1);

        document.getElementById('ram-text').innerText = ramPercent + '%';
        document.getElementById('ram-bar').style.width = ramPercent + '%';
        document.getElementById('ram-used').innerText = ramUsed;
        document.getElementById('ram-total').innerText = ramTotal;

        // Add to system log
        addToLog(`Metrics updated: CPU ${cpuVal}%, RAM ${ramPercent}%`);

    } catch (error) {
        console.error('Error fetching metrics:', error);
        addToLog(`Error fetching metrics: ${error.message}`);
    }
}

function addToLog(message) {
    const log = document.getElementById('system-log');
    const entry = document.createElement('div');

    // Memberi warna merah jika ada kata 'Error' atau 'failed'
    const isError = message.toLowerCase().includes('error') || message.toLowerCase().includes('failed');
    const textColor = isError ? 'text-red-400' : 'text-green-400';

    entry.className = textColor;
    entry.innerHTML = `> ${new Date().toLocaleTimeString()} ${message}`;

    log.prepend(entry);
    if (log.children.length > 50) log.lastChild.remove();
}

// Poll metrics every 3 seconds
setInterval(fetchMetrics, 3000);
fetchMetrics(); // Initial call

// --- File Upload Logic ---
const fileInput = document.getElementById('dropzone-file');
const fileNameDisplay = document.getElementById('file-name');

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        fileNameDisplay.innerText = e.target.files[0].name;
    }
});

document.getElementById('uploadForm').addEventListener('submit', async function (e) {
    e.preventDefault();
    const file = fileInput.files[0];
    if (!file) {
        alert('Please select a file first.');
        return;
    }

    const formData = new FormData();
    formData.append('file', file);

    const resultDiv = document.getElementById('result');
    const loadingDiv = document.getElementById('loading');

    resultDiv.classList.add('hidden');
    loadingDiv.classList.remove('hidden');

    try {
        const response = await fetch(LOG_API_URL, {
            method: 'POST',
            body: formData
        });
        const data = await response.json();

        loadingDiv.classList.add('hidden');
        resultDiv.classList.remove('hidden');

        if (data.error) {
            resultDiv.innerHTML = `<strong class="text-red-500">Error:</strong> ${data.error}`;
        } else {
            // Basic Markdown Parsing
            let htmlContent = data.analysis
                .replace(/\*\*(.*?)\*\*/g, '<strong class="text-white">$1</strong>')
                .replace(/\n/g, '<br>');
            resultDiv.innerHTML = htmlContent;
            addToLog(`Log analysis completed for ${file.name}`);
        }
    } catch (err) {
        loadingDiv.classList.add('hidden');
        resultDiv.classList.remove('hidden');
        resultDiv.innerHTML = `<strong class="text-red-500">Failed to connect to server.</strong>Ensure the Python backend is running on port 5000.`;
        addToLog(`Analysis failed: Server connection error`);
    }
});
