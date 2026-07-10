from flask import Flask, render_template_string, jsonify

application = Flask(__name__)

# Ultra-Modern Colorful Neon DevOps Portfolio Template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lalitha Prasad | DevOps Cloud Architect</title>
    <!-- Bootstrap 5 -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- FontAwesome for high-quality Devops logos -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --bg-dark: #060b26;
            --card-bg: #0b143c;
            --neon-blue: #00f2fe;
            --neon-purple: #9b51e0;
            --neon-pink: #ff007f;
            --neon-green: #00ff87;
        }
        
        body { 
            background-color: var(--bg-dark); 
            color: #f8fafc; 
            font-family: 'Poppins', sans-serif;
            overflow-x: hidden;
        }
        
        /* Animated Colorful Header Section */
        .hero-section { 
            background: radial-gradient(circle at top right, rgba(155, 81, 224, 0.2), transparent), 
                        radial-gradient(circle at bottom left, rgba(0, 242, 254, 0.15), transparent);
            padding: 100px 0 60px 0; 
            position: relative;
        }
        
        .name-title {
            font-family: 'Orbitron', sans-serif;
            font-weight: 700;
            font-size: 3.5rem;
            background: linear-gradient(45deg, var(--neon-blue), var(--neon-purple), var(--neon-pink));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: 0 0 30px rgba(0, 242, 254, 0.3);
        }

        .subtitle {
            font-family: 'Orbitron', sans-serif;
            letter-spacing: 2px;
            color: var(--neon-green);
            font-weight: 600;
        }
        
        /* Colorful Glowing Cards */
        .logo-card { 
            background-color: var(--card-bg); 
            border: 1px solid rgba(255, 255, 255, 0.05); 
            border-radius: 16px;
            transition: all 0.4s ease;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            position: relative;
            overflow: hidden;
        }
        
        .logo-card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; width: 100%; height: 4px;
        }
        
        /* Individual Card Top Borders with custom neon colors */
        .card-azure::before { background: var(--neon-blue); }
        .card-aws::before { background: #ff9900; }
        .card-git::before { background: #f05032; }
        .card-ai::before { background: var(--neon-pink); }
        
        .logo-card:hover { 
            transform: translateY(-10px) scale(1.02); 
            box-shadow: 0 15px 40px rgba(0, 242, 254, 0.2);
            border-color: rgba(0, 242, 254, 0.4);
        }
        
        .devops-icon { font-size: 3.5rem; margin-bottom: 15px; }
        .azure-icon { color: var(--neon-blue); text-shadow: 0 0 15px rgba(0, 242, 254, 0.6); }
        .aws-icon { color: #ff9900; text-shadow: 0 0 15px rgba(255, 153, 0, 0.6); }
        .git-icon { color: #f05032; text-shadow: 0 0 15px rgba(240, 80, 50, 0.6); }
        .ai-icon { color: var(--neon-pink); text-shadow: 0 0 15px rgba(255, 0, 127, 0.6); }
        
        /* Pipeline Flow Visualizer Component */
        .pipeline-tracker {
            background: rgba(11, 20, 60, 0.6);
            border: 1px dashed rgba(255, 255, 255, 0.1);
            border-radius: 12px;
            padding: 25px;
        }
        
        .step-badge {
            background: rgba(255,255,255,0.05);
            padding: 10px 15px;
            border-radius: 30px;
            display: inline-block;
            border: 1px solid rgba(255,255,255,0.1);
            font-size: 0.9rem;
        }
        
        .step-active {
            border-color: var(--neon-green);
            color: var(--neon-green);
            background: rgba(0, 255, 135, 0.1);
            box-shadow: 0 0 15px rgba(0, 255, 135, 0.2);
        }
        
        .arrow-connector {
            color: rgba(255,255,255,0.2);
            font-size: 1.2rem;
        }
    </style>
</head>
<body>

    <!-- Main Header / Hero Section -->
    <header class="hero-section text-center">
        <div class="container">
            <div class="badge bg-danger mb-3 px-3 py-2 text-uppercase" style="letter-spacing: 1px; box-shadow: 0 0 10px var(--neon-pink);">
                <i class="fa-solid fa-bolt me-1"></i> Continuous Deployment Active
            </div>
            <h1 class="name-title mb-2">Lalitha Prasad</h1>
            <p class="subtitle text-uppercase mb-4">Cloud & DevOps Specialist</p>
            <p class="mx-auto text-muted lead" style="max-width: 700px; font-size: 1.1rem;">
                Welcome to my colorful tech-arena! This application serves as a live architecture node hosted on 
                <span class="text-white fw-bold">AWS Elastic Beanstalk</span>. Every change triggers an fully autonomous pipeline, passing through rigid quality test walls and automated AI gatekeepers.
            </p>
        </div>
    </header>

    <!-- Interactive Pipeline Visual Tracker -->
    <section class="container my-4 text-center">
        <div class="pipeline-tracker mx-auto" style="max-width: 850px;">
            <h5 class="text-muted mb-3 text-uppercase small" style="letter-spacing: 2px;">Live Deployment Execution Path</h5>
            <div class="d-flex flex-column flex-md-row align-items-center justify-content-center gap-3">
                <div class="step-badge"><i class="fa-solid fa-code-commit me-1"></i> Git Push</div>
                <div class="arrow-connector"><i class="fa-solid fa-chevron-right d-none d-md-inline"></i><i class="fa-solid fa-chevron-down d-inline d-md-none"></i></div>
                <div class="step-badge"><i class="fa-solid fa-gears me-1"></i> Azure Build</div>
                <div class="arrow-connector"><i class="fa-solid fa-chevron-right d-none d-md-inline"></i><i class="fa-solid fa-chevron-down d-inline d-md-none"></i></div>
                <div class="step-badge"><i class="fa-solid fa-robot me-1 text-warning"></i> Gemini AI Review</div>
                <div class="arrow-connector"><i class="fa-solid fa-chevron-right d-none d-md-inline"></i><i class="fa-solid fa-chevron-down d-inline d-md-none"></i></div>
                <div class="step-badge step-active"><i class="fa-solid fa-cloud-arrow-up me-1"></i> AWS Beanstalk Live</div>
            </div>
        </div>
    </section>

    <!-- High-Tech Stack Grid -->
    <section class="container my-5">
        <div class="row g-4 justify-content-center">
            <!-- Azure DevOps Card -->
            <div class="col-md-5 col-lg-3">
                <div class="card logo-card card-azure p-4 h-100 text-center">
                    <i class="fa-solid fa-infinity devops-icon azure-icon"></i>
                    <h5 class="text-white fw-bold">Azure DevOps</h5>
                    <p class="small text-muted mb-0">Manages continuous orchestration, task building, and repository sync operations seamlessly.</p>
                </div>
            </div>
            <!-- AWS Card -->
            <div class="col-md-5 col-lg-3">
                <div class="card logo-card card-aws p-4 h-100 text-center">
                    <i class="fa-brands fa-aws devops-icon aws-icon"></i>
                    <h5 class="text-white fw-bold">AWS Hosting</h5>
                    <p class="small text-muted mb-0">Scalable cloud runtime platform utilizing micro-compute architecture inside Elastic Beanstalk.</p>
                </div>
            </div>
            <!-- Git Card -->
            <div class="col-md-5 col-lg-3">
                <div class="card logo-card card-git p-4 h-100 text-center">
                    <i class="fa-brands fa-git-alt devops-icon git-icon"></i>
                    <h5 class="text-white fw-bold">Git Source</h5>
                    <p class="small text-muted mb-0">Immutable tracking of codebase releases, atomic version branches, and push automation webhooks.</p>
                </div>
            </div>
            <!-- Gemini AI Card -->
            <div class="col-md-5 col-lg-3">
                <div class="card logo-card card-ai p-4 h-100 text-center">
                    <i class="fa-solid fa-brain devops-icon ai-icon"></i>
                    <h5 class="text-white fw-bold">Gemini AI Gate</h5>
                    <p class="small text-muted mb-0">Autonomous decision node checking logic arrays and parsing logs to authorize production traffic.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="text-center py-4 border-top border-secondary opacity-70 mt-5">
        <p class="mb-0 text-muted small">&copy; 2026 Lalitha Prasad Portfolio | SentinelOps Platform. Infrastructure Node Status: <span class="text-success fw-bold">Healthy</span></p>
    </footer>

</body>
</html>
"""

@application.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)

@application.route("/health")
def health():
    return jsonify(status="healthy"), 200

if __name__ == "__main__":
    application.run(host="0.0.0.0", port=5000)