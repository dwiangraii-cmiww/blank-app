<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kalkulator Kimia Digital & Tabel Periodik</title>
    <style>
        :root {
            --primary: #1a5276;
            --secondary: #2874a6;
            --accent: #3498db;
            --success: #27ae60;
            --warning: #f39c12;
            --light: #ecf0f1;
            --dark: #2c3e50;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
            min-height: 100vh;
        }
        header {
            background: linear-gradient(90deg, var(--primary), var(--secondary));
            color: white;
            padding: 25px;
            text-align: center;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }
        header h1 { font-size: 32px; margin-bottom: 5px; }
        header p { opacity: 0.9; font-size: 16px; }
        
        .container {
            max-width: 1100px;
            margin: 20px auto;
            padding: 0 15px;
        }
        
        /* Tab Navigation */
        .tabs {
            display: flex;
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
        .tab-btn {
            flex: 1;
            padding: 18px;
            border: none;
            background: white;
            cursor: pointer;
            font-size: 15px;
            font-weight: 700;
            color: #7f8c8d;
            transition: all 0.3s;
            border-bottom: 4px solid transparent;
        }
        .tab-btn:hover { background: #f8f9fa; }
        .tab-btn.active {
            color: var(--accent);
            border-bottom: 4px solid var(--accent);
            background: #f0f8ff;
        }
        
        /* Content Sections */
        .content-section {
            display: none;
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
            animation: fadeIn 0.4s ease;
        }
        .content-section.active { display: block; }
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(15px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .section-title {
            color: var(--primary);
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid var(--light);
        }
        
        /* Forms */
        .form-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
        }
        @media (max-width: 768px) { .form-grid { grid-template-columns: 1fr; } }
        
        .form-group { margin-bottom: 18px; }
        label { display: block; margin-bottom: 6px; font-weight: 600; color: var(--dark); }
        input, select {
            width: 100%;
            padding: 12px 15px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 16px;
            transition: all 0.3s;
        }
        input:focus, select:focus {
            outline: none;
            border-color: var(--accent);
            box-shadow: 0 0 0 3px rgba(52, 152, 219, 0.1);
        }
        
        button.calculate-btn {
            width: 100%;
            padding: 15px;
            background: linear-gradient(90deg, var(--accent), var(--secondary));
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 18px;
            font-weight: 700;
            cursor: pointer;
            margin-top: 10px;
            transition: transform 0.2s;
        }
        button.calculate-btn:hover { transform: translateY(-2px); }
        button.calculate-btn:active { transform: translateY(0); }
        
        /* Result Box */
        .result-box {
            margin-top: 25px;
            padding: 20px;
            background: linear-gradient(135deg, #d5f5e3, #abebc6);
            border-left: 5px solid var(--success);
            border-radius: 8px;
            display: none;
        }
        .result-box.show { display: block; animation: slideIn 0.3s ease; }
        @keyframes slideIn {
            from { opacity: 0; transform: translateX(-10px); }
            to { opacity: 1; transform: translateX(0); }
        }
        .result-label { font-size: 14px; color: #666; }
        .result-value { font-size: 32px; font-weight: bold; color: var(--success); margin: 5px 0; }
        .result-note { font-size: 13px; color: #666; font-style: italic; }
        
        /* Periodic Table Styling */
        .search-box { margin-bottom: 20px; }
        .search-box input {
            background: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="%23999" stroke-width="2"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/></svg>') no-repeat 15px center;
            padding-left: 45px;
            background-size: 20px;
        }
        
        .table-container { overflow-x: auto; }
        table.periodic-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 14px;
        }
        table.periodic-table th {
            background: linear-gradient(90deg, var(--primary), var(--secondary));
            color: white;
            padding: 14px;
            text-align: center;
            font-weight: 600;
        }
        table.periodic-table td {
            padding: 12px 10px;
            border: 1px solid #e0e0e0;
            text-align: center;
            transition: all 0.2s;
        }
        table.periodic-table tr:hover { background: #f0f8ff; }
        table.periodic-table tr:nth-child(even) { background: #f9f9f9; }
        
        .highlight-row { background: #fff3cd !important; font-weight: bold; }
        
        /* Info Box */
        .info-box {
            background: #e8f4f8;
            border-radius: 8px;
            padding: 15px;
            margin-top: 20px;
        }
        .info-box h4 { color: var(--primary); margin-bottom: 10px; }
        
    </style>
</head>
<body>

<header>
    <h1>🧪 KALKULATOR KIMIA DIGITAL</h1>
    <p>Pembuatan Larutan • Pengenceran • Tabel Periodik Lengkap</p>
</header>

<div class="container">
    
    <!-- TAB NAVIGATION -->
    <div class="tabs">
        <button class="tab-btn active" onclick="openTab('prep')">📌 Pembuatan Larutan</button>
        <button class="tab-btn" onclick="openTab('dilution')">📌 Pengenceran</button>
        <button class="tab-btn" onclick="openTab('table')">📌 Tabel Periodik</button>
    </div>

    <!-- 1. PEMBUATAN LARUTAN -->
    <div id="prep" class="content-section active">
        <h2 class="section-title">💧 Pembuatan Larutan (Massa = M × V × Mr)</h2>
        <p style="margin-bottom:20px; color:#666;">Menghitung massa zat padatan yang dibutuhkan untuk membuat larutan dengan konsentrasi tertentu.</p>
        
        <div class="form-grid">
            <div class="form-group">
                <label for="chemicalSelect">🏷️ Pilih Zat Terlarut</label>
                <select id="chemicalSelect" onchange="updateMrDisplay()">
                    <option value="">-- Pilih Zat Kimia --</option>
                </select>
            </div>
            <div class="form-group">
                <label>📊 Massa Molar (Mr)</label>
                <input type="text" id="currentMr" value="-" disabled style="background:#f5f5f5; color:#888;">
            </div>
            <div class="form-group">
                <label for="volPrep">🧪 Volume Larutan Akhir (mL)</label>
                <input type="number" id="volPrep" placeholder="Contoh: 500">
            </div>
            <div class="form-group">
                <label for="concPrep">📈 Konsentrasi Akhir (Molar)</label>
                <input type="number" id="concPrep" placeholder="Contoh: 0.5">
            </div>
        </div>
        
        <button class="calculate-btn" onclick="calculateMass()">Hitung Massa Zat</button>
        
        <div class="result-box" id="resultPrep">
            <div class="result-label">Massa yang perlu ditimbang:</div>
            <div class="result-value" id="valPrep">0 gram</div>
            <div class="result-note">Rumus: Massa (g) = Molaritas × Volume (L) × Mr</div>
        </div>
        
        <div class="info-box">
            <h4>📝 Cara Penggunaan:</h4>
            <ol style="padding-left:20px; color:#555;">
                <li>Pilih zat terlarut dari dropdown (Mr otomatis muncul)</li>
                <li>Masukkan volume larutan yang ingin dibuat (dalam mL)</li>
                <li>Masukkan konsentrasi molar yang diinginkan</li>
                <li>Klik "Hitung Massa Zat" untuk melihat hasil</li>
            </ol>
        </div>
    </div>

    <!-- 2. PENGENCERAN -->
    <div id="dilution" class="content-section">
        <h2 class="section-title">💧 Pengenceran Larutan (C₁V₁ = C₂V₂)</h2>
        <p style="margin-bottom:20px; color:#666;">Menghitung volume larutan stok (pekat) yang diperlukan untuk membuat larutan encer.</p>
        
        <div class="form-grid">
            <div class="form-group">
                <label for="c1">📊 Konsentrasi Larutan Stok (C₁) - M</label>
                <input type="number" id="c1" placeholder="Contoh: 1">
            </div>
            <div class="form-group">
                <label for="c2">📈 Konsentrasi Target (C₂) - M</label>
                <input type="number" id="c2" placeholder="Contoh: 0.1">
            </div>
            <div class="form-group">
                <label for="v2">🧪 Volume Target (V₂) - mL</label>
                <input type="number" id="v2" placeholder="Contoh: 100">
            </div>
        </div>
        
        <button class="calculate-btn" onclick="calculateDilution()">Hitung Volume Pengenceran</button>
        
        <div class="result-box" id="resultDil">
            <div class="result-label">Volume larutan stok yang diambil (V₁):</div>
            <div class="result-value" id="valDil">0 mL</div>
            <div class="result-note">Tambahkan air secukupnya hingga volume total mencapai <span id="textV2">0</span> mL</div>
        </div>
        
        <div class="info-box">
            <h4>📝 Rumus C₁V₁ = C₂V₂:</h4>
            <ul style="padding-left:20px; color:#555;">
                <li><strong>C₁</strong>: Konsentrasi larutan stok (pekat)</li>
                <li><strong>V₁</strong>: Volume larutan stok yang diambil</li>
                <li><strong>C₂</strong>: Konsentrasi target yang diinginkan</li>
                <li><strong>V₂</strong>: Volume target larutan akhir</li>
            </ul>
        </div>
    </div>

    <!-- 3. TABEL PERIODIK -->
    <div id="table" class="content-section">
        <h2 class="section-title">📘 Tabel Periodik Unsur Lengkap</h2>
        <p style="margin-bottom:20px; color:#666;">Data Nomor Atom, Massa Atom Relatif (Mr), dan informasi unsur.</p>
        
        <div class="search-box">
            <input type="text" id
