# 🤖 SentinelOps-Lite: Autonomous AI-Gated CI/CD Pipeline

A production-ready, multi-cloud CI/CD pipeline that automatically builds, tests, evaluates, and deploys a Python Flask application. The deployment is controlled by a Google Gemini AI decision gate that analyzes test results before approving production deployment to AWS Elastic Beanstalk.

---

# 📌 Features

- ✅ Multi-stage Azure DevOps YAML Pipeline
- ✅ Automated Build & Unit Testing using Pytest
- ✅ AI-powered Release Approval using Google Gemini 2.5 Flash
- ✅ Automated Deployment to AWS Elastic Beanstalk
- ✅ Secure Secret Management with Azure Variable Groups
- ✅ Flask Web Application
- ✅ Production-ready deployment using Gunicorn

---

# 🏗️ Architecture

```text
                     SentinelOps-Lite Architecture

        ┌─────────────────┐
        │   Developer     │
        │   Git Push      │
        └────────┬────────┘
                 │
                 ▼
      ┌─────────────────────┐
      │ Azure DevOps Repo   │
      └────────┬────────────┘
               │
               ▼
      ┌─────────────────────┐
      │ Azure Pipeline      │
      │ Build & Unit Tests  │
      └────────┬────────────┘
               │
      Test Results Artifact
               │
               ▼
      ┌─────────────────────┐
      │ Google Gemini AI    │
      │ Intelligent Gate    │
      └────────┬────────────┘
       APPROVE │  REJECT
               │
               ▼
      ┌─────────────────────┐
      │ AWS Elastic         │
      │ Beanstalk           │
      └─────────────────────┘
```

---

# ⚙️ Pipeline Workflow

## Stage 1 – Build & Test (CI)

- Checkout source code
- Install Python dependencies
- Create Python virtual environment
- Execute unit tests using **Pytest**
- Generate test telemetry (`test_results.txt`)
- Publish test results as a pipeline artifact

---

## Stage 2 – AI Decision Gate

The AI Gate performs an intelligent evaluation before deployment.

### Process

- Downloads the test artifact
- Reads the generated test report
- Sends telemetry to Google Gemini API
- Gemini analyzes the test outcome
- Returns one of two decisions:

```
APPROVE
```

or

```
REJECT
```

Deployment continues only when the response is **APPROVE**.

---

## Stage 3 – Deployment

If the AI approves:

- Install AWS Elastic Beanstalk CLI
- Authenticate using Azure DevOps secret variables
- Deploy application
- Launch/update the AWS Elastic Beanstalk environment

---

# 🛠️ Technology Stack

| Component | Technology |
|------------|------------|
| CI/CD | Azure DevOps Pipelines |
| Cloud | AWS Elastic Beanstalk |
| AI Decision Engine | Google Gemini 2.5 Flash |
| Backend | Flask |
| Runtime | Python 3.11 |
| WSGI Server | Gunicorn |
| Testing | Pytest |
| UI | HTML5 + Bootstrap 5 |
| Secrets | Azure Variable Groups |

---

# 📂 Project Structure

```text
sentinelops-lite/
│
├── azure-pipelines.yml
│
├── app/
│   ├── app.py
│   ├── test_app.py
│   ├── requirements.txt
│   ├── Procfile
│   └── templates/
│
├── pipeline/
│   ├── agent.py
│   └── requirements.txt
│
└── README.md
```

---

# 🚀 CI/CD Flow

```text
Developer Push
      │
      ▼
Azure DevOps Pipeline
      │
      ▼
Build Application
      │
      ▼
Run Pytest
      │
      ▼
Generate test_results.txt
      │
      ▼
Google Gemini AI
      │
 ┌────┴────┐
 │         │
Reject   Approve
 │         │
 │         ▼
 │   AWS Elastic
 │   Beanstalk Deploy
 │
 ▼
Pipeline Failed
```

---

# 🔐 Security

SentinelOps-Lite follows secure DevOps practices.

- No secrets stored in source code
- API keys injected at runtime
- AWS credentials stored securely
- Azure Variable Groups used for secret management
- Environment variables used throughout the pipeline

---

# 🔑 Required Azure DevOps Variables

Create a Variable Group named:

```
sentinelops-secrets
```

Add the following secret variables:

| Variable |
|----------|
| GEMINI_API_KEY |
| AWS_ACCESS_KEY_ID |
| AWS_SECRET_ACCESS_KEY |
| AWS_DEFAULT_REGION |

Mark every value as **Secret**.

---

# 💻 Local Setup

## Clone Repository

```bash
git clone https://github.com/your-username/sentinelops-lite.git

cd sentinelops-lite
```

---

## Install Application Dependencies

```bash
pip install -r app/requirements.txt
```

---

## Install AI Agent Dependencies

```bash
pip install -r pipeline/requirements.txt
```

---

## Configure Gemini API Key

### Windows PowerShell

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

### Linux/macOS

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

---

## Create Sample Test Report

```bash
echo "2 passed in 0.12s" > test_results.txt
```

---

## Run AI Agent

```bash
python pipeline/agent.py
```

Example output:

```
Reading test results...

Sending telemetry to Gemini...

Decision:

APPROVE
```

---

# 🧪 Running Unit Tests

```bash
cd app

pytest
```

Generate detailed logs:

```bash
pytest -v > test_results.txt
```

---

# ☁️ Deploy to AWS

After the AI Gate approves the build, Azure DevOps automatically executes:

```bash
eb init
```

```bash
eb deploy
```

The Flask application is deployed to:

```
AWS Elastic Beanstalk Environment

sentinelops-lite-env
```

---

# 📊 Pipeline Stages

| Stage | Description |
|---------|-------------|
| Build | Install dependencies |
| Test | Execute Pytest |
| Publish | Upload test telemetry |
| AI Gate | Gemini evaluates results |
| Deploy | AWS Elastic Beanstalk deployment |

---

# 🎯 Benefits

- Intelligent deployment approvals
- Fully automated CI/CD
- Reduced human intervention
- Secure secret management
- Production-ready architecture
- Easy to extend with additional AI rules
- Multi-cloud DevOps workflow

---

# 📌 Future Enhancements

- SonarQube Code Quality Analysis
- Docker Containerization
- Kubernetes Deployment
- Terraform Infrastructure Automation
- Slack & Microsoft Teams Notifications
- GitHub Actions Support
- Email Alerts
- AI-based Risk Scoring
- Rollback Automation
- Security Vulnerability Scanning

---

