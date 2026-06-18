// ParallelBench Web Dashboard
// Pake Chart.js buat visualisasi hasil benchmark

let benchData = null;
let chartInstance = null;

// Sample data (biar langsung bisa liat)
const SAMPLE_DATA = [
    {algorithm:'sorting',variant:'bitonic',size:1000,cpu:12.3456,gpu:2.1345,speedup:5.78},
    {algorithm:'sorting',variant:'bitonic',size:10000,cpu:156.789,gpu:8.4567,speedup:18.54},
    {algorithm:'sorting',variant:'bitonic',size:100000,cpu:1845.23,gpu:45.6789,speedup:40.42},
    {algorithm:'matrix',variant:'multiply',size:100,cpu:45.6789,gpu:1.2345,speedup:37.02},
    {algorithm:'matrix',variant:'multiply',size:500,cpu:2345.1,gpu:45.6789,speedup:51.35},
    {algorithm:'matrix',variant:'multiply',size:1000,cpu:18765.43,gpu:123.4567,speedup:152.0},
    {algorithm:'image',variant:'blur',size:262144,cpu:1234.5678,gpu:23.4567,speedup:52.65},
    {algorithm:'image',variant:'blur',size:1048576,cpu:4987.65,gpu:67.8901,speedup:73.46},
    {algorithm:'prefix',variant:'scan',size:10000,cpu:1.2345,gpu:0.4567,speedup:2.7},
    {algorithm:'prefix',variant:'scan',size:100000,cpu:12.3456,gpu:2.3456,speedup:5.27},
    {algorithm:'prefix',variant:'scan',size:1000000,cpu:145.6789,gpu:12.3456,speedup:11.8},
    {algorithm:'floyd',variant:'warshall',size:256,cpu:345.6789,gpu:15.4321,speedup:22.41},
    {algorithm:'floyd',variant:'warshall',size:512,cpu:2890.12,gpu:98.7654,speedup:29.26},
    {algorithm:'floyd',variant:'warshall',size:1024,cpu:23123.45,gpu:876.5432,speedup:26.38}
];

document.addEventListener('DOMContentLoaded', () => {
    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('csvFile');
    const clickUpload = document.getElementById('clickUpload');
    const loadSample = document.getElementById('loadSample');

    uploadArea.addEventListener('click', () => fileInput.click());
    clickUpload.addEventListener('click', (e) => { e.preventDefault(); fileInput.click(); });
    fileInput.addEventListener('change', handleFile);
    loadSample.addEventListener('click', (e) => { e.preventDefault(); loadSampleData(); });
    
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '#6C63FF';
        uploadArea.style.background = '#18183a';
    });
    
    uploadArea.addEventListener('dragleave', () => {
        uploadArea.style.borderColor = '#333';
        uploadArea.style.background = '#12122a';
    });
    
    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '#333';
        uploadArea.style.background = '#12122a';
        if (e.dataTransfer.files.length > 0) {
            fileInput.files = e.dataTransfer.files;
            handleFile();
        }
    });
    
    document.getElementById('algoSelect').addEventListener('change', renderChart);
    document.getElementById('chartType').addEventListener('change', renderChart);
});

function parseCSV(text) {
    const lines = text.trim().split('\n');
    if (lines.length < 2) return [];
    
    const headers = lines[0].split(',').map(h => h.trim().toLowerCase());
    const results = [];
    
    for (let i = 1; i < lines.length; i++) {
        const values = lines[i].split(',').map(v => v.trim());
        if (values.length !== headers.length) continue;
        
        const row = {};
        headers.forEach((h, idx) => {
            row[h] = values[idx];
        });
        
        results.push({
            algorithm: row.algorithm || 'unknown',
            variant: row.variant || '',
            size: parseInt(row.data_size) || 0,
            cpu: parseFloat(row.cpu_time_ms) || 0,
            gpu: parseFloat(row.gpu_time_ms) || 0,
            speedup: parseFloat(row.speedup) || 0
        });
    }
    
    return results;
}

function handleFile() {
    const file = document.getElementById('csvFile').files[0];
    if (!file) return;
    
    const reader = new FileReader();
    reader.onload = (e) => {
        const data = parseCSV(e.target.result);
        if (data.length === 0) {
            alert('Could not parse CSV. Check format: algorithm,variant,data_size,cpu_time_ms,gpu_time_ms,speedup');
            return;
        }
        benchData = data;
        renderAll();
    };
    reader.readAsText(file);
}

function loadSampleData() {
    benchData = SAMPLE_DATA;
    renderAll();
}

function renderAll() {
    if (!benchData || benchData.length === 0) return;
    
    renderSummary();
    populateAlgoSelect();
    renderChart();
    renderTable();
    
    document.getElementById('summarySection').style.display = 'block';
    document.getElementById('chartsSection').style.display = 'block';
    document.getElementById('tableSection').style.display = 'block';
}

function renderSummary() {
    if (!benchData) return;
    
    const algos = new Set(benchData.map(d => d.algorithm));
    const totalTests = benchData.length;
    const bestSpeedup = Math.max(...benchData.map(d => d.speedup));
    const avgSpeedup = benchData.reduce((s, d) => s + d.speedup, 0) / benchData.length;
    
    document.getElementById('summaryCards').innerHTML = `
        <div class="card">
            <div class="card-value">${algos.size}</div>
            <div class="card-label">Algorithms</div>
        </div>
        <div class="card">
            <div class="card-value">${totalTests}</div>
            <div class="card-label">Test Cases</div>
        </div>
        <div class="card">
            <div class="card-value">${bestSpeedup.toFixed(1)}x</div>
            <div class="card-label">Best Speedup</div>
        </div>
        <div class="card">
            <div class="card-value">${avgSpeedup.toFixed(1)}x</div>
            <div class="card-label">Avg Speedup</div>
        </div>
    `;
}

function populateAlgoSelect() {
    if (!benchData) return;
    const select = document.getElementById('algoSelect');
    const algos = [...new Set(benchData.map(d => d.algorithm))];
    select.innerHTML = algos.map(a => `<option value="${a}">${a}</option>`).join('');
}

function renderChart() {
    if (!benchData) return;
    
    const algo = document.getElementById('algoSelect').value;
    const chartType = document.getElementById('chartType').value;
    
    const data = benchData.filter(d => d.algorithm === algo).sort((a, b) => a.size - b.size);
    if (data.length === 0) return;
    
    const sizes = data.map(d => d.size.toLocaleString());
    
    if (chartInstance) chartInstance.destroy();
    
    const ctx = document.getElementById('chart').getContext('2d');
    
    if (chartType === 'comparison') {
        chartInstance = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: sizes,
                datasets: [
                    {
                        label: 'CPU',
                        data: data.map(d => d.cpu),
                        backgroundColor: 'rgba(74, 144, 217, 0.8)',
                        borderColor: '#4A90D9',
                        borderWidth: 1
                    },
                    {
                        label: 'GPU',
                        data: data.map(d => d.gpu),
                        backgroundColor: 'rgba(231, 76, 60, 0.8)',
                        borderColor: '#E74C3C',
                        borderWidth: 1
                    }
                ]
            },
            options: {
                responsive: true,
                plugins: {
                    title: { display: true, text: `${algo} - CPU vs GPU (ms)`, color: '#fff' },
                    legend: { labels: { color: '#ccc' } }
                },
                scales: {
                    x: { ticks: { color: '#999' }, grid: { color: '#1a1a2e' } },
                    y: { 
                        type: 'logarithmic',
                        ticks: { color: '#999' }, 
                        grid: { color: '#1a1a2e' },
                        title: { display: true, text: 'Time (ms)', color: '#999' }
                    }
                }
            }
        });
    } else {
        chartInstance = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: sizes,
                datasets: [{
                    label: 'Speedup (x)',
                    data: data.map(d => d.speedup),
                    backgroundColor: 'rgba(46, 204, 113, 0.8)',
                    borderColor: '#2ECC71',
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    title: { display: true, text: `${algo} - Speedup Ratio`, color: '#fff' },
                    legend: { labels: { color: '#ccc' } }
                },
                scales: {
                    x: { ticks: { color: '#999' }, grid: { color: '#1a1a2e' } },
                    y: { 
                        ticks: { color: '#999' }, 
                        grid: { color: '#1a1a2e' },
                        title: { display: true, text: 'Speedup (x)', color: '#999' }
                    }
                }
            }
        });
    }
}

function renderTable() {
    if (!benchData) return;
    const tbody = document.getElementById('tableBody');
    tbody.innerHTML = benchData
        .sort((a, b) => a.algorithm.localeCompare(b.algorithm) || a.size - b.size)
        .map(d => `
            <tr>
                <td>${d.algorithm}</td>
                <td>${d.variant}</td>
                <td>${d.size.toLocaleString()}</td>
                <td>${d.cpu.toFixed(2)}</td>
                <td>${d.gpu.toFixed(2)}</td>
                <td style="color:${d.speedup > 20 ? '#2ECC71' : d.speedup > 5 ? '#F39C12' : '#E74C3C'}">${d.speedup.toFixed(1)}x</td>
            </tr>
        `).join('');
}
