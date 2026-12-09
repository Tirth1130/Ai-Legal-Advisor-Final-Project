# ⚖️ AI Legal Advisor PRO — Full-Stack Legal Intelligence Suite

[![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue.svg?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688.svg?logo=fastapi)](https://fastapi.tiangolo.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite%203-003B57.svg?logo=sqlite)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-success.svg)]()

> **Enterprise-grade, statutory-grounded full-stack legal intelligence workspace.** Grounded in the **Bharatiya Nyaya Sanhita (BNS 2023)**, **Bharatiya Nagarik Suraksha Sanhita (BNSS 2023)**, **Bharatiya Sakshya Adhiniyam (BSA 2023)**, and Central Indian Enactments.

---

## 🌐 Live Public Website (Works Immediately — No Setup Required)

Anyone can open and use the live deployed app directly in any browser:
- 🚀 **Live Web App:** **[https://ai-legal-advisor-pro.vercel.app/](https://ai-legal-advisor-pro.vercel.app/)**
- 📚 **Interactive Swagger API Docs:** [https://ai-legal-advisor-pro.vercel.app/docs](https://ai-legal-advisor-pro.vercel.app/docs)
- 🔍 **Live Health Check:** [https://ai-legal-advisor-pro.vercel.app/status](https://ai-legal-advisor-pro.vercel.app/status)

---

## 🚀 Quick Start (Run Locally on Your Own PC)

> **Note:** Localhost URLs (`127.0.0.1:8005`) only open **after** you start the local server on your computer using one of the steps below. For instant online access without downloading anything, use the [Live Web App](https://ai-legal-advisor-pro.vercel.app/) above.

### Option 1: One-Click Launch (Windows)
Download or extract the project, then double-click:
```bat
run.bat
```
*or in PowerShell:*
```powershell
.\run.ps1
```
The script automatically detects Python, verifies dependencies, frees port `8005`, and opens your browser to `http://127.0.0.1:8005/`.

---

### Option 2: Command Line (Cross-Platform)

1. **Clone or download the repository:**
   ```bash
   git clone https://github.com/Tirth1130/Ai-Legal-Advisor-Final-Project.git
   cd Ai-Legal-Advisor-Final-Project
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the backend server:**
   ```bash
   python -m uvicorn main:app --host 127.0.0.1 --port 8005 --reload
   ```

4. **Once the server is running, open in your browser:**
   - 🌐 **Web Interface:** `http://127.0.0.1:8005/`
   - 📚 **Interactive Swagger API Docs:** `http://127.0.0.1:8005/docs`
   - 🔍 **System Health Status:** `http://127.0.0.1:8005/status`

---

## ☁️ Zero-Install Browser Preview (GitHub Codespaces)

You can run this application entirely in the cloud without installing anything on your PC:

1. Click **Code** (green button at top of this GitHub repo).
2. Switch to the **Codespaces** tab.
3. Click **Create codespace on main**.
4. GitHub will automatically install dependencies, boot the server, and forward the port to open the web app inside your browser!

---

## 🌐 Live Cloud Hosting (Render & Vercel Ready)

### Option A: Deploy on Render (Recommended for FastAPI + SQLite)
1. Push this repo to GitHub.
2. Go to [render.com](https://render.com/) -> **New +** -> **Web Service** -> connect your GitHub repository.
3. Render automatically reads [`render.yaml`](render.yaml) (or set **Build Command**: `pip install -r requirements.txt` and **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`).
4. Click **Deploy Web Service**.

### Option B: Deploy on Vercel
1. Push this repo to GitHub.
2. Go to [vercel.com](https://vercel.com/) -> **Add New Project** -> import your GitHub repository.
3. [`vercel.json`](vercel.json) automatically configures `@vercel/python` for `main.py` and uses `/tmp/legal_advisor.db` for serverless SQLite storage.
4. Click **Deploy**.

---

## 🏛️ Key Features

### 1. 11 Statutory Legal Domains & 36 Topics
- **Property & Tenancy Law**: Security deposits, Section 106 eviction notice, RERA builder delays, Vineeta Sharma coparcenary rights.
- **Contract & Commercial Law**: Section 138 cheque bounce notice, Section 27 non-compete clauses, liquidated damages.
- **Employment & Labour Law**: Unpaid salary recovery, relieving certificates, 90-day POSH statutory inquiry, Gratuity Act.
- **Consumer Protection Law**: E-commerce refunds, e-Daakhil consumer forum filings, CCPA dark patterns 2023.
- **Family & Matrimonial Law**: Cooling-off waiver in mutual divorce, Rajnesh v. Neha maintenance guidelines, DV Act.
- **Cyber Law & Digital Fraud**: UPI fraud 1930 golden hour recovery, RBI zero-liability circular, DPDP Act 2023.
- **Criminal Law & Police Procedures**: BNS 2023 transitions, Section 35 BNSS arrest notice, Zero FIR rules, anticipatory bail.
- **Corporate, Startup & Business Law**: MSME Samadhaan 45-day compound interest rule, founders agreements, vesting schedules.
- **Intellectual Property Rights (IPR)**: Trademark registration, Cadila 7-point passing-off test, copyright fair use.
- **Constitutional & Civil Rights**: Online RTI filing, traffic police DigiLocker validity, Article 32/226 writs.
- **Tax, Insurance & Motor Accidents**: MACT Sarla Verma formula, insurance ombudsman, Section 148A reassessment.

### 2. Landmark Supreme Court Precedents Hub
- Integrated briefs and ratio decidendi for historic rulings:
  - *D.K. Basu v. State of West Bengal* (Arrest safeguards)
  - *Lalita Kumari v. Govt of UP* (Mandatory FIR registration)
  - *K.S. Puttaswamy v. Union of India* (Fundamental Right to Privacy)
  - *Vineeta Sharma v. Rakesh Sharma* (Daughter coparcenary rights)
  - *Sarla Verma v. DTC* (MACT compensation multipliers)
  - *Amardeep Singh v. Harveen Kaur* (Divorce cooling-off waiver)
  - *Shreya Singhal v. Union of India* (Free speech & Section 66A IT Act)
  - *Cadila Health Care v. Cadila Pharmaceuticals* (Passing off tests)
- 1-click citation copy and personal bookmarking system.

### 3. 5 Statutory Legal Calculators
- 🧮 **Gratuity Calculator**: Payment of Gratuity Act statutory formula with ₹20 Lakh cap.
- ⏱️ **Cheque Bounce Limitation Tracker**: Section 138 NI Act 30-day notice and 15-day cure tracking.
- 🏠 **Tenant Security Deposit Settlement**: Automated itemized deduction breakdown under TPA.
- 🚗 **MACT Accident Dependency Award**: Sarla Verma age multipliers and loss of consortium formula.
- ⚖️ **Consumer Court Pecuniary Jurisdiction**: Directs claims to District, State, or National Commission.

### 4. 10 Production Legal Notice Drafters
Split-screen drafting studio that outputs stamp-ready notices in Markdown and PDF/Print format:
1. Tenancy Security Deposit Refund Demand Notice (TPA Sec 108)
2. Unpaid Wages & Relieving Certificate Statutory Demand (Payment of Wages Act)
3. Section 138 Cheque Bounce Statutory Demand Notice (Negotiable Instruments Act)
4. Defective Goods & Service Deficiency Notice (Consumer Protection Act)
5. Commercial Breach of Contract & Damages Demand (Indian Contract Act)
6. Cease and Desist Notice for Defamation & Harassment (BNS 356 / IT Act)
7. Landlord's Notice to Vacate Leased Premises (Section 106 TPA)
8. Formal Application under Section 6(1) Right to Information (RTI Act)
9. Mutual Non-Disclosure & Confidentiality Agreement (NDA)
10. Escalation Notice for Rejection of Health Claim (Insurance Ombudsman)

### 5. Interactive Aesthetics & Sound Ambience
- Dynamic canvas particle constellation network.
- 4-way theme switcher (Cyber Onyx, Court Executive, Aurora Borealis, Royal Sapphire).
- Zero-dependency Web Audio API chime synthesizer.

---

## 🧪 Testing

Run the automated backend test suite:
```bash
python test_backend.py
```
*Validates 100% of the API endpoints, calculation models, landmark database, document drafters, and security filters.*

---

## 📄 License
This project is licensed under the [MIT License](LICENSE).
