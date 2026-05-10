from flask import Flask, render_template_string, request, redirect
import os
from preprocessing import load_data
from model import analyze_fraud_network
from visualization import generate_network_graph

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs('static', exist_ok=True)

def perform_analysis(file_path):
    df = load_data(file_path)
    G, suspicious, degree_centrality = analyze_fraud_network(df)
    generate_network_graph(G, suspicious, degree_centrality)
    return suspicious.to_html(classes='table table-hover table-bordered', index=False)

@app.route('/', methods=['GET', 'POST'])
def index():
    suspicious_table = ""
    if request.method == 'POST':
        if 'file' not in request.files: return redirect(request.url)
        file = request.files['file']
        if file.filename == '': return redirect(request.url)
        
        path = os.path.join(UPLOAD_FOLDER, "current_data.csv")
        file.save(path)
        suspicious_table = perform_analysis(path)
    else:
        if os.path.exists("transactions.csv"):
            suspicious_table = perform_analysis("transactions.csv")

    html_template = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Fraud Guard | Network Intelligence</title>
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
        <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap" rel="stylesheet">
        <style>
            :root {{
                --primary: #6366f1;
                --secondary: #a855f7;
                --danger: #ef4444;
                --success: #10b981;
                --dark: #1e293b;
            }}
            
            body {{ 
                background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
                font-family: 'Poppins', sans-serif; 
                color: #f8fafc; 
                min-height: 100vh;
                margin: 0;
                padding-bottom: 50px;
            }}

            .hero-section {{
                background: linear-gradient(to right, rgba(99, 102, 241, 0.1), rgba(168, 85, 247, 0.1));
                padding: 60px 0;
                border-bottom: 1px solid rgba(255,255,255,0.1);
                margin-bottom: 40px;
            }}

            .glass-card {{
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(12px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 24px;
                overflow: hidden;
                box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
                transition: all 0.3s ease;
            }}

            .glass-card:hover {{
                transform: translateY(-5px);
                border-color: rgba(99, 102, 241, 0.4);
            }}

            .card-header-gradient {{
                background: linear-gradient(90deg, var(--primary), var(--secondary));
                padding: 15px 25px;
                font-weight: 700;
                letter-spacing: 0.5px;
                text-transform: uppercase;
                font-size: 0.9rem;
            }}

            .card-header-danger {{
                background: linear-gradient(90deg, #dc2626, #ef4444);
                padding: 15px 25px;
                font-weight: 700;
                letter-spacing: 0.5px;
                text-transform: uppercase;
                font-size: 0.9rem;
            }}

            .upload-container {{
                background: rgba(255, 255, 255, 0.03);
                border: 2px dashed rgba(255, 255, 255, 0.1);
                border-radius: 20px;
                padding: 30px;
                margin-top: -80px;
                z-index: 100;
                position: relative;
            }}

            .btn-glow {{
                background: linear-gradient(90deg, var(--primary), var(--secondary));
                border: none;
                color: white;
                font-weight: 600;
                padding: 12px 35px;
                border-radius: 12px;
                box-shadow: 0 0 20px rgba(99, 102, 241, 0.4);
                transition: 0.3s;
            }}

            .btn-glow:hover {{
                transform: scale(1.05);
                box-shadow: 0 0 30px rgba(168, 85, 247, 0.6);
                color: white;
            }}

            .custom-file-input {{
                background: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                color: white;
                border-radius: 12px;
                padding: 10px;
            }}

            .custom-file-input:focus {{
                background: rgba(255, 255, 255, 0.1);
                color: white;
                border-color: var(--primary);
                box-shadow: none;
            }}

            .table {{ color: #e2e8f0; margin-bottom: 0; }}
            .table thead {{ background: rgba(0,0,0,0.2); }}
            .table-hover tbody tr:hover {{ background: rgba(255,255,255,0.05); }}
            
            .badge-fraud {{
                background: rgba(239, 68, 68, 0.2);
                color: #fca5a5;
                border: 1px solid rgba(239, 68, 68, 0.3);
                padding: 5px 12px;
                border-radius: 20px;
                font-size: 0.8rem;
            }}

            img {{ 
                border-radius: 15px; 
                filter: contrast(1.1) brightness(1.1);
                transition: 0.5s;
            }}
            
            img:hover {{ transform: scale(1.02); }}

            .status-dot {{
                height: 10px;
                width: 10px;
                background-color: var(--success);
                border-radius: 50%;
                display: inline-block;
                margin-right: 8px;
                box-shadow: 0 0 10px var(--success);
            }}
        </style>
    </head>
    <body>
        <div class="hero-section text-center">
            <div class="container">
                <h1 class="display-3 fw-bold mb-2">Fraud<span style="color:var(--primary)">Guard</span></h1>
                <p class="lead opacity-75">Advanced Graph Intelligence & Pattern Detection System</p>
                <div class="mt-4">
                    <span class="badge bg-dark border border-secondary me-2 px-3 py-2">
                        <span class="status-dot"></span> System Live
                    </span>
                    <span class="badge bg-dark border border-secondary px-3 py-2">
                        🛡️ AI Engine Active
                    </span>
                </div>
            </div>
        </div>

        <div class="container mt-n5">
            <div class="row justify-content-center mb-5">
                <div class="col-md-8">
                    <div class="upload-container text-center">
                        <form method="post" enctype="multipart/form-data" class="row g-3 align-items-center">
                            <div class="col-sm-8">
                                <input type="file" name="file" class="form-control custom-file-input" accept=".csv">
                            </div>
                            <div class="col-sm-4">
                                <button type="submit" class="btn btn-glow w-100">Run Analysis</button>
                            </div>
                        </form>
                    </div>
                </div>
            </div>
            
            <div class="row g-4">
                <div class="col-xl-8">
                    <div class="glass-card">
                        <div class="card-header-gradient">
                            🌐 Transaction Network Topology
                        </div>
                        <div class="card-body p-4 text-center">
                            <img src="/static/fraud_network.png?v={os.urandom(8).hex()}" class="img-fluid" alt="Network Analysis">
                        </div>
                    </div>
                </div>
                <div class="col-xl-4">
                    <div class="glass-card h-100">
                        <div class="card-header-danger">
                            ⚠️ High-Risk Entities Detected
                        </div>
                        <div class="card-body p-0">
                            <div class="table-responsive">
                                {suspicious_table.replace('table ', 'table table-borderless ')}
                            </div>
                            <div class="p-3">
                                <div class="alert bg-dark border-danger text-light mb-0 small" style="border-radius: 15px;">
                                    <strong>Centrality Analysis:</strong> Accounts marked in red have the highest transaction density, indicating potential money-laundering hubs.
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </body>
    </html>
    """
    return render_template_string(html_template)
