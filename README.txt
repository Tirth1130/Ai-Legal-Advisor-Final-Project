AI LEGAL ADVISOR PRO - STATUTORY WORKSPACE & RESEARCH SUITE
=============================================================
Version: 3.0.0
Grounded in Bharatiya Nyaya Sanhita (BNS 2023), BNSS 2023, BSA 2023 & Central Indian Acts

WHAT IS AI LEGAL ADVISOR PRO?
------------------------------
AI Legal Advisor PRO is an enterprise-grade full-stack legal intelligence workspace
providing structured, statutory-grounded legal advice, landmark case research,
interactive legal calculators, client case dossier management, and automated
document notice drafting.

11 SUPPORTED LEGAL DOMAINS:
---------------------------
1. Property & Tenancy Law (Security deposits, eviction under Section 106, RERA builder delay, Vineeta Sharma coparcenary)
2. Contract & Commercial Law (Section 138 cheque bounce, non-compete Section 27, liquidated damages, NDAs, e-contracts)
3. Employment & Labour Law (Unpaid wages recovery, relieving letters, POSH inquiry 90-day procedure, statutory gratuity, PF)
4. Consumer Protection Law (Defective products, e-Daakhil filing, CCPA dark patterns 2023, airline flight delays, e-commerce)
5. Family & Matrimonial Law (Mutual divorce cooling-off waiver, Rajnesh v. Neha maintenance, child custody, DV Act protection)
6. Cyber Law & Digital Fraud (UPI scam 1930 golden hour, RBI Zero Liability, deepfakes, sextortion, DPDP Act 2023 privacy rights)
7. Criminal Law & Police Procedures (Bharatiya Nyaya Sanhita 2023, BNSS Section 35 arrest notice, Zero FIR, Section 482 anticipatory bail)
8. Corporate, Startup & Business Law (MSME Samadhaan 45-day compound interest rule, founders agreements, vesting schedules, LLP vs Pvt Ltd)
9. Intellectual Property Rights (IPR) (Trademark registration TM vs (R), Cadila passing off 7-point test, copyright fair dealing, patents)
10. Constitutional & Civil Rights (Online RTI 30-day timeline, traffic police DigiLocker validity, Writ Petitions under Article 32/226)
11. Tax, Insurance & Motor Accidents (MACT Sarla Verma formula, health insurance ombudsman, Section 148A reassessment notices)


KEY WORKSPACE CAPABILITIES:
---------------------------
1. AI Legal Advisor & Case Analyzer:
   - Grounded legal analysis with Risk Assessment gauge (Low/Moderate/High/Critical)
   - Statutory Limitation Period alerts (e.g. 30 days for cheque notice, 3 years for civil breach)
   - Cross-statutory precedent citations from Supreme Court of India
   - Interactive Follow-Up chat assistant for continuous case consultation
   - 1-Click "Save to Dossier", "Export Markdown", and "Print-Ready Letterhead"

2. Landmark Case Precedents Hub:
   - Complete briefs for landmark rulings: D.K. Basu (Arrest safeguards), Lalita Kumari (Mandatory FIR),
     Puttaswamy (Right to Privacy), Vineeta Sharma (Daughters property rights), Sarla Verma (MACT Multipliers),
     Amardeep Singh (Divorce cooling-off waiver), Shreya Singhal (Section 66A IT Act), Cadila (Trademarks), etc.
   - 1-Click Bluebook / Indian Law citation copy and user bookmarking

3. 5 Statutory Legal Calculators:
   - Gratuity Calculator (Payment of Gratuity Act 1972 statutory formula & Rs. 20 Lakh cap)
   - Cheque Bounce Limitation Timeline Tracker (Section 138 NI Act 30-day/15-day milestones)
   - Tenant Security Deposit Settlement & Deduction Calculator (Transfer of Property Act)
   - MACT Motor Accident Dependency Compensation Calculator (Sarla Verma age multipliers)
   - Pecuniary Jurisdiction & Court Fee Estimator (District / State / National Commission)

4. Legal Notice Drafter Studio (10 Production-Ready Templates):
   - Real-time split-screen preview: fill form fields on left, watch stamp-ready notice format on right!
   - 10 Templates:
     1. Tenancy Security Deposit Refund Demand Notice (TPA Sec 108)
     2. Unpaid Wages & Relieving Certificate Statutory Demand (Payment of Wages Act)
     3. Section 138 Cheque Bounce Statutory Demand Notice (Negotiable Instruments Act)
     4. Defective Goods & Service Deficiency Notice (Consumer Protection Act)
     5. Commercial Breach of Contract & Damages Demand (Indian Contract Act)
     6. Cease and Desist Notice for Defamation & Harassment (BNS 356 / IT Act)
     7. Landlord's Notice to Vacate Leased Premises (Section 106 TPA)
     8. Formal Application under Section 6(1) Right to Information (RTI Act)
     9. Mutual Non-Disclosure & Confidentiality Agreement (NDA)
     10. Escalation Notice for Rejection of Health/Motor Claim (Insurance Ombudsman)

5. Interactive Rights & Compliance Checklists:
   - Police Stop, Interrogation & Arrest Safeguards (D.K. Basu / BNSS)
   - Tenant Move-In / Move-Out Inspection & Dispute Prevention
   - UPI & Banking Fraud Golden Hour Recovery Checklist
   - Real-time animated progress bars and completion percentages

6. Emergency Helplines & Sovereign Portals Directory:
   - 1-Click telephone dial links & direct government portals:
     * Cyber Crime 1930 (cybercrime.gov.in)
     * Consumer Helpline 1915 (consumerhelpline.gov.in / edaakhil.nic.in)
     * National Emergency 112 (112.gov.in)
     * Senior Citizen Elder Line 14567 (elderline.dosje.gov.in)
     * NALSA Free Legal Aid 15100 (nalsa.gov.in)
     * MSME Samadhaan (samadhaan.msme.gov.in)

7. Luxury UI, Background & Audio Ambience:
   - Interactive Canvas background with glowing particle constellation network
   - 4-Way Professional Theme Switcher:
     * Cyber Onyx (Dark)
     * Court Executive (Light)
     * Ethereal Aurora Borealis (Teal/Emerald)
     * Imperial Royal Sapphire (Navy & Gold)
   - Pure Web Audio API chime sound synthesizer with Mute / Audio On toggle


HOW TO RUN:
-----------
Option 1: In PowerShell terminal (recommended):
  .\run.ps1
  OR
  py -m uvicorn main:app --host 127.0.0.1 --port 8005 --reload

Option 2: Double-click or run "run.bat":
  .\run.bat
  Automatically detects Python 3.10+, installs packages, frees port 8005,
  and opens http://127.0.0.1:8005/ in your browser.

Option 3: Direct Python path:
  & "$env:LOCALAPPDATA\Programs\Python\Python310\python.exe" -m uvicorn main:app --host 127.0.0.1 --port 8005 --reload


HOW TO RUN TESTS:
-----------------
Run:
  py -3.10 test_backend.py

Verifies 100% of endpoints, calculators, landmark database, notice templates,
and authentication with zero errors.
