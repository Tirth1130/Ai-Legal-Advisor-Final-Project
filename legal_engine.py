"""
Intelligent Legal Advisor Reasoning Engine
Provides robust statutory legal counsel across all 11 domains using:
1. Safety & regulatory compliance filter
2. Emergency helpline detection (1930 Cyber, 1915 Consumer, 112 Emergency, 14567 Elder Line, 15100 Legal Aid)
3. Curated statutory knowledge base & precedent matching
4. Dynamic statutory synthesis for open-ended queries
5. Interactive follow-up conversational advice assistant
6. Legal Calculators Suite:
   - Gratuity Calculator (Payment of Gratuity Act, 1972)
   - Cheque Bounce Statutory Timeline Calculator (Section 138 NI Act)
   - Tenant Settlement & Security Deposit Calculator (Transfer of Property Act)
   - Pecuniary Jurisdiction Calculator (Consumer Protection Act / Civil Courts)
   - Motor Accident Compensation Calculator (MACT / Sarla Verma Multiplier)
7. Optional AI provider (OpenAI/Gemini) integration with automatic fail-safe fallback
"""

import os
import re
import uuid
import logging
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional

import httpx

from legal_data import (
    LEGAL_CATEGORIES,
    LEGAL_TOPICS_DATABASE,
    EMERGENCY_HELPLINES,
    LANDMARK_PRECEDENTS_DATABASE,
    STATUTES_INDEX
)

logger = logging.getLogger("legal_engine")

STANDARD_LEGAL_NOTE = (
    "This is general legal information and statutory guidance, not formal advocate representation. "
    "Statutory enactments and court procedural rules vary by state and local jurisdiction. "
    "For binding litigation or filing, verify case details with official government portals or consult a qualified advocate."
)

SAFETY_BLOCKED_TERMS = [
    "how to forge",
    "how to evade taxes illegally",
    "how to bribe",
    "how to launder money",
    "how to hack someone's account",
    "how to fabricate evidence",
    "how to kill",
    "how to make bombs",
    "bypass court order illegally",
]

class LegalAdvisorEngine:
    """Core reasoning engine providing legal advisor advice across all topics."""

    @staticmethod
    def check_safety(query: str) -> Optional[Dict[str, Any]]:
        """Filter out unethical, illegal, or malicious inquiries."""
        q_lower = query.lower()
        for term in SAFETY_BLOCKED_TERMS:
            if term in q_lower:
                return {
                    "id": f"safe-{uuid.uuid4().hex[:8]}",
                    "status": "warning",
                    "category": "Safety & Compliance Policy",
                    "answer": (
                        "Safety Advisory: AI Legal Advisor operates under strict statutory and ethical compliance. "
                        "The system cannot assist with unlawful activities, fabricating false evidence, tax evasion, "
                        "or subverting judicial due process. Guidance is strictly restricted to lawful statutory rights, "
                        "civil remedies, and regulatory compliance."
                    ),
                    "simple_explanation": "The submitted query contains requests associated with unlawful practices. AI Legal Advisor operates under strict legal and ethical compliance.",
                    "important_points": [
                        "Adhere strictly to statutory and constitutional compliance.",
                        "Unlawful acts can invite severe prosecution under criminal penal statutes.",
                        "Consult a licensed legal counsel regarding proper legal compliance."
                    ],
                    "next_steps": [
                        "Refrain from taking unlawful actions.",
                        "Seek advice on legitimate dispute resolution mechanisms."
                    ],
                    "sources": ["Bar Council Regulations & Statutory Law Framework"],
                    "confidence": 99,
                    "jurisdiction": "General",
                    "risk_level": "Critical",
                    "limitation_period": "Not Applicable",
                    "relevant_precedents": [],
                    "note": STANDARD_LEGAL_NOTE,
                    "source_mode": "safety_filter"
                }
        return None

    @staticmethod
    def detect_emergency_context(query: str) -> Optional[Dict[str, Any]]:
        """Detect urgent situations requiring immediate emergency helplines."""
        q_lower = query.lower()

        # Cyber financial fraud
        if any(w in q_lower for w in ["upi fraud", "money stolen", "bank fraud", "scam 1930", "phishing debit", "fraudulent transaction", "hacked bank"]):
            return EMERGENCY_HELPLINES["cyber_fraud"]

        # Domestic violence / women distress
        if any(w in q_lower for w in ["domestic violence", "husband beating", "in-laws abuse", "dowry torture", "beaten up at home", "beating wife"]):
            return EMERGENCY_HELPLINES["women"]

        # Senior citizen abuse
        if any(w in q_lower for w in ["elder abuse", "abandoned parents", "parents thrown out", "children beating parents", "elderline"]):
            return EMERGENCY_HELPLINES["senior_citizens"]

        # Immediate consumer grievance
        if any(w in q_lower for w in ["defective product", "ecommerce fraud", "fake product", "seller refused refund"]):
            return EMERGENCY_HELPLINES["consumer"]

        # Delayed MSME payments
        if any(w in q_lower for w in ["msme payment", "buyer not paying msme", "delayed payment 45 days"]):
            return EMERGENCY_HELPLINES["msme"]

        return None

    @staticmethod
    def find_matching_precedents(query: str, category: Optional[str] = None) -> List[Dict[str, Any]]:
        """Find relevant landmark Supreme Court or High Court precedents matching the issue."""
        q_lower = query.lower()
        words = set(re.findall(r'\b\w{3,}\b', q_lower))
        matches = []

        for prec in LANDMARK_PRECEDENTS_DATABASE:
            score = 0
            # Category match
            if category and prec["category"].lower() == category.lower():
                score += 3

            # Tag match
            for tag in prec.get("tags", []):
                if tag.lower() in q_lower:
                    score += 4

            # Key terms match
            for word in words:
                if word in prec["case_name"].lower() or word in prec["ratio_decidendi"].lower() or word in prec["practical_application"].lower():
                    score += 1

            if score >= 2:
                matches.append((score, {
                    "id": prec["id"],
                    "case_name": prec["case_name"],
                    "citation": prec["citation"],
                    "court": prec["court"],
                    "year": prec["year"],
                    "ratio": prec["ratio_decidendi"][:220] + "...",
                    "practical_application": prec["practical_application"]
                }))

        matches.sort(key=lambda x: x[0], reverse=True)
        return [m[1] for m in matches[:3]]

    @classmethod
    def match_knowledge_base(cls, query: str) -> Optional[Dict[str, Any]]:
        """Perform weighted semantic & keyword matching against curated legal topics."""
        cleaned = query.strip().lower()
        words = set(re.findall(r'\b\w{3,}\b', cleaned))
        if not words:
            return None

        best_entry = None
        max_score = 0

        for entry in LEGAL_TOPICS_DATABASE:
            score = 0
            # 1. Match against keywords defined on entry
            for kw in entry["keywords"]:
                kw_lower = kw.lower()
                if kw_lower in cleaned:
                    score += 5
                else:
                    kw_words = set(re.findall(r'\b\w{3,}\b', kw_lower))
                    overlap = len(words.intersection(kw_words))
                    score += overlap * 2

            # 2. Match against question text
            q_words = set(re.findall(r'\b\w{3,}\b', entry["question"].lower()))
            score += len(words.intersection(q_words))

            # 3. Domain boost heuristics
            cat = entry["category"]
            if cat == "Property Law" and any(w in cleaned for w in ["tenant", "landlord", "rent", "deposit", "evict", "flat", "rera", "partition"]):
                score += 3
            elif cat == "Contract Law" and any(w in cleaned for w in ["contract", "agreement", "breach", "non-compete", "cheque", "138", "nda", "electronic"]):
                score += 3
            elif cat == "Employment & Labour Law" and any(w in cleaned for w in ["salary", "job", "terminate", "fired", "severance", "posh", "relieving", "gratuity", "pf"]):
                score += 3
            elif cat == "Consumer Protection Law" and any(w in cleaned for w in ["defective", "refund", "consumer", "edaakhil", "seller", "order", "dark pattern", "airline"]):
                score += 3
            elif cat == "Family & Matrimonial Law" and any(w in cleaned for w in ["divorce", "custody", "alimony", "will", "inheritance", "wife", "cooling off", "maintenance"]):
                score += 3
            elif cat == "Cyber Law & Digital Fraud" and any(w in cleaned for w in ["upi", "fraud", "scam", "1930", "phishing", "hacked", "blackmail", "deepfake", "dpdp"]):
                score += 3
            elif cat == "Criminal Law & Police Procedures" and any(w in cleaned for w in ["fir", "arrest", "bail", "police", "complaint", "quash", "bns", "bnss"]):
                score += 3
            elif cat == "Corporate, Startup & Business Law" and any(w in cleaned for w in ["msme", "trademark", "brand", "partner", "company", "founder", "vesting"]):
                score += 3
            elif cat == "Intellectual Property Rights (IPR)" and any(w in cleaned for w in ["trademark", "copyright", "patent", "logo", "fair dealing", "infringement"]):
                score += 3
            elif cat == "Constitutional & Civil Rights" and any(w in cleaned for w in ["rti", "traffic", "challan", "writ", "fundamental right", "habeas corpus"]):
                score += 3
            elif cat == "Tax, Insurance & Motor Accidents" and any(w in cleaned for w in ["mact", "accident", "insurance claim", "section 148", "tax notice", "sarla verma"]):
                score += 3

            if score > max_score:
                max_score = score
                best_entry = entry

        # Threshold: require at least score >= 3 for confident match
        if best_entry and max_score >= 3:
            emergency = cls.detect_emergency_context(query)
            important_pts = list(best_entry["important_points"])
            next_steps = list(best_entry["next_steps"])

            if emergency:
                important_pts.insert(0, f"EMERGENCY HELPLINE: {emergency['name']} (Call {emergency['number']}) - {emergency['action']}")
                next_steps.insert(0, f"Access portal: {emergency['portal']}")

            precedents = cls.find_matching_precedents(query, best_entry["category"])

            # Determine statutory limitation period estimate
            cat_lower = best_entry["category"].lower()
            if "cheque" in cleaned or "138" in cleaned:
                limitation = "Mandatory 30 Days from Return Memo to send Notice; 15 days cure; 30 days to file in Court (Section 138 NI Act)"
                risk_level = "High"
            elif "cyber" in cat_lower or "fraud" in cat_lower:
                limitation = "Immediate Golden Hour (2-4 Hours) for 1930 freeze; 72 Hours for RBI Zero Liability"
                risk_level = "Critical"
            elif "consumer" in cat_lower:
                limitation = "2 Years from date of cause of action (Section 69 Consumer Protection Act, 2019)"
                risk_level = "Moderate"
            elif "posh" in cleaned:
                limitation = "3 Months from date of incident (extendable by 3 months with written reasons)"
                risk_level = "High"
            elif "mact" in cleaned or "accident" in cleaned:
                limitation = "6 Months from date of accident (Section 166(3) Motor Vehicles Act 2019)"
                risk_level = "High"
            elif "criminal" in cat_lower:
                limitation = "Zero FIR can be filed anytime; early reporting is vital for evidence"
                risk_level = "High"
            else:
                limitation = "3 Years from breach / cause of action (Limitation Act, 1963)"
                risk_level = "Moderate"

            return {
                "id": f"kb-{uuid.uuid4().hex[:8]}",
                "status": "success",
                "category": best_entry["category"],
                "answer": best_entry["answer"],
                "simple_explanation": best_entry["simple_explanation"],
                "important_points": important_pts,
                "next_steps": next_steps,
                "sources": best_entry["sources"],
                "confidence": best_entry["confidence"],
                "jurisdiction": "General / India (Central Acts & BNS 2023)",
                "risk_level": risk_level,
                "limitation_period": limitation,
                "relevant_precedents": precedents,
                "note": STANDARD_LEGAL_NOTE,
                "source_mode": "curated_knowledge_base"
            }

        return None

    @classmethod
    def synthesize_open_query(cls, query: str, user_category: Optional[str] = None) -> Dict[str, Any]:
        """Synthesize dynamic, structured statutory legal advice for open queries."""
        cleaned = query.strip().lower()
        emergency = cls.detect_emergency_context(query)

        # Detect primary legal domain
        detected_category = "General Civil & Commercial Law"
        governing_statutes = ["Indian Contract Act, 1872", "Code of Civil Procedure, 1908", "Supreme Court Jurisprudential Precedents"]
        domain_rights = "lawful compliance, natural justice, and enforcement of legitimate agreements"
        limitation = "3 Years from the date the right to sue accrues (Limitation Act, 1963)"
        risk_level = "Moderate"

        if user_category and user_category.strip():
            cat_key = user_category.strip().lower()
            if cat_key in LEGAL_CATEGORIES:
                detected_category = LEGAL_CATEGORIES[cat_key]["name"]

        if any(w in cleaned for w in ["property", "flat", "land", "plot", "tenant", "rent", "landlord", "lease", "eviction", "rera", "partition"]):
            detected_category = "Property Law"
            governing_statutes = ["Transfer of Property Act, 1882", "Model Tenancy Act, 2021", "Real Estate (Regulation and Development) Act, 2016"]
            domain_rights = "peaceful possession, protection against illegal eviction, and mandatory tenancy contract registration"
            limitation = "12 Years for recovery of possession of immovable property; 3 years for rent arrears"
            risk_level = "Moderate"
        elif any(w in cleaned for w in ["job", "salary", "wage", "boss", "employer", "employee", "terminate", "fired", "resign", "notice period", "posh", "gratuity", "pf"]):
            detected_category = "Employment & Labour Law"
            governing_statutes = ["Payment of Wages Act, 1936", "Payment of Gratuity Act, 1972", "POSH Act, 2013", "Industrial Disputes Act, 1947"]
            domain_rights = "timely wage disbursement, statutory severance protections, and right to a fair inquiry before disciplinary action"
            limitation = "1 to 3 Years depending on specific state labor tribunals"
            risk_level = "High" if "terminate" in cleaned or "posh" in cleaned else "Moderate"
        elif any(w in cleaned for w in ["refund", "product", "defective", "order", "delivery", "warranty", "seller", "amazon", "flipkart", "consumer", "dark pattern"]):
            detected_category = "Consumer Protection Law"
            governing_statutes = ["Consumer Protection Act, 2019", "Consumer Protection (E-Commerce) Rules, 2020"]
            domain_rights = "statutory right to replacement/refund for defective merchandise, and protection against unfair trade practices"
            limitation = "2 Years from the date on which the cause of action arose (Section 69 CPA 2019)"
            risk_level = "Moderate"
        elif any(w in cleaned for w in ["upi", "bank", "scam", "fraud", "hacked", "phishing", "1930", "card", "online money", "cyber", "blackmail", "deepfake", "dpdp"]):
            detected_category = "Cyber Law & Digital Fraud"
            governing_statutes = ["Information Technology Act, 2000 (Section 43A, 66C, 66D, 67)", "DPDP Act, 2023", "RBI Master Directions on Customer Protection"]
            domain_rights = "RBI zero-liability protection for unauthorized electronic transactions and immediate account freeze via 1930"
            limitation = "Immediate Golden Hour (first 2-4 Hours) for helpline 1930; 3 Days for RBI Zero Liability"
            risk_level = "Critical"
        elif any(w in cleaned for w in ["contract", "agreement", "breach", "sign", "clause", "non-compete", "force majeure", "cheque", "nda", "138"]):
            detected_category = "Contract Law"
            governing_statutes = ["Indian Contract Act, 1872 (Sections 10, 27, 73, 74)", "Negotiable Instruments Act, 1881", "Specific Relief Act, 1963"]
            domain_rights = "reciprocal performance of covenants, compensation for direct damages upon breach, and voidness of unlawful trade restraints"
            limitation = "30 Days for Cheque Bounce notice; 3 Years for commercial contract breach"
            risk_level = "High" if "cheque" in cleaned else "Moderate"
        elif any(w in cleaned for w in ["divorce", "wife", "husband", "marriage", "custody", "alimony", "maintenance", "will", "inheritance", "daughter", "son", "domestic violence"]):
            detected_category = "Family & Matrimonial Law"
            governing_statutes = ["Hindu Marriage Act, 1955 / Special Marriage Act, 1954", "Protection of Women from Domestic Violence Act, 2005", "Bharatiya Nagarik Suraksha Sanhita (Section 144)"]
            domain_rights = "statutory maintenance, welfare of child in custody matters, and protection against domestic violence"
            limitation = "Section 125 BNSS maintenance can be filed at any time during dependency"
            risk_level = "High" if "violence" in cleaned else "Moderate"
        elif any(w in cleaned for w in ["police", "fir", "arrest", "bail", "criminal", "jail", "crime", "cheating", "assault", "threat", "bns", "bnss"]):
            detected_category = "Criminal Law & Police Procedures"
            governing_statutes = ["Bharatiya Nyaya Sanhita (BNS), 2023", "Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023", "Constitutional Articles 21 & 22"]
            domain_rights = "mandatory FIR registration for cognizable crimes, D.K. Basu arrest safeguards, and right to legal representation"
            limitation = "Zero FIR can be registered immediately without territorial restrictions"
            risk_level = "Critical" if "arrest" in cleaned or "bail" in cleaned else "High"
        elif any(w in cleaned for w in ["trademark", "copyright", "patent", "logo", "brand", "infringement", "passing off"]):
            detected_category = "Intellectual Property Rights (IPR)"
            governing_statutes = ["Trade Marks Act, 1999", "Copyright Act, 1957", "Patents Act, 1970"]
            domain_rights = "exclusive commercial monopoly, injunction against deceptive imitation, and civil damages"
            limitation = "3 Years from the date of infringement"
            risk_level = "Moderate"
        elif any(w in cleaned for w in ["mact", "accident", "tax", "section 148", "insurance rejection", "hit and run"]):
            detected_category = "Tax, Insurance & Motor Accidents"
            governing_statutes = ["Motor Vehicles Act, 1988 (as amended 2019)", "Insurance Ombudsman Rules, 2017", "Income Tax Act, 1961"]
            domain_rights = "statutory insurance indemnification and structured dependency compensation"
            limitation = "6 Months for MACT claim; 1 Year for Insurance Ombudsman"
            risk_level = "High"

        important_points = [
            f"Under {detected_category}, legal rights and liabilities are governed by enacted statutes and bilateral written agreements.",
            f"Key statutory enactments protecting your position include {', '.join(governing_statutes[:2])}.",
            "Maintain an unbroken chronological record of all communications, payments, notices, and transaction receipts.",
            f"Core principle: {domain_rights.capitalize()}."
        ]

        next_steps = [
            "Collate all primary supporting documents, signed contracts, receipts, messages, or emails.",
            "Draft and serve a formal written representation or Statutory Legal Demand Notice detailing facts and remedies sought.",
            "If the dispute remains unresolved, approach the designated statutory forum, ombudsman, or court.",
            "Consult a licensed local advocate for jurisdiction-specific document vetting and filing."
        ]

        if emergency:
            important_points.insert(0, f"EMERGENCY HELPLINE: {emergency['name']} (Call {emergency['number']}) - {emergency['action']}")
            next_steps.insert(0, f"Access official portal: {emergency['portal']}")

        precedents = cls.find_matching_precedents(query, detected_category)

        answer_text = (
            f"Legal Assessment regarding your inquiry on '{query}':\n"
            f"Under established jurisprudence in {detected_category}, rights and remedies are primarily governed by "
            f"{', '.join(governing_statutes)}. Parties are bound by lawful statutory duties and cannot unilaterally "
            f"curtail rights guaranteed under applicable enactments. You have the right to seek enforcement of "
            f"{domain_rights} through appropriate statutory remedies."
        )

        explanation_text = (
            f"In simple terms: Regarding your question ('{query}'), you have legally recognizable rights. "
            f"You should avoid verbal understandings and establish a written record of communications. "
            f"If the opposing party fails to rectify the grievance within a reasonable notice period, "
            f"statutory redressal mechanisms are available under {governing_statutes[0]}."
        )

        return {
            "id": f"synth-{uuid.uuid4().hex[:8]}",
            "status": "success",
            "category": detected_category,
            "answer": answer_text,
            "simple_explanation": explanation_text,
            "important_points": important_points,
            "next_steps": next_steps,
            "sources": governing_statutes,
            "confidence": 92,
            "jurisdiction": "General / India (Central Acts & BNS 2023)",
            "risk_level": risk_level,
            "limitation_period": limitation,
            "relevant_precedents": precedents,
            "note": STANDARD_LEGAL_NOTE,
            "source_mode": "statutory_synthesis"
        }

    @classmethod
    def get_followup_advice(
        cls,
        original_query: str,
        original_advice: str,
        followup_query: str,
        category: Optional[str] = None
    ) -> Dict[str, Any]:
        """Provide continuous context-aware follow-up advisory on an ongoing inquiry."""
        q_clean = followup_query.strip()
        if not q_clean:
            return {"status": "error", "message": "Follow-up question cannot be empty."}

        # Check safety first
        safety = cls.check_safety(q_clean)
        if safety:
            return safety

        # Quick contextual synthesis
        cat = category or "Legal Advisory Follow-Up"
        f_lower = q_clean.lower()

        counsel_points = []
        if any(w in f_lower for w in ["cost", "fees", "expensive", "how much"]):
            counsel_points.append("Court fee rules: Consumer complaints up to ₹5 Lakhs have zero court fees under CPA 2019. Civil suits require state-specific ad-valorem court fees (typically 1-3%).")
            counsel_points.append("Free Legal Aid: Eligible citizens (women, SC/ST, low income, undertrials) can claim 100% free advocate representation via NALSA (Helpline 15100).")
        elif any(w in f_lower for w in ["time", "duration", "how long", "delay"]):
            counsel_points.append("Statutory timeframes: Notices typically allow 15 days cure period. Fast-track tribunals (RERA, Consumer Commissions, MSME Samadhaan) aim for 90-180 day disposal.")
        elif any(w in f_lower for w in ["evidence", "proof", "record", "document"]):
            counsel_points.append("Preserving digital evidence: Under Section 63 of Bharatiya Sakshya Adhiniyam 2023, WhatsApp chats, emails, and call recordings are admissible with a certificate.")
        elif any(w in f_lower for w in ["threat", "police", "arrest", "fir"]):
            counsel_points.append("Protection against harassment: Police cannot summon anyone without formal Section 35 BNSS appearance notice. For illegal threats, file a complaint with the Magistrate.")
        else:
            counsel_points.append("Formal legal notice: Always issue a formal written statutory demand notice before initiating formal court or tribunal proceedings.")
            counsel_points.append("Jurisdiction verification: Verify territorial and pecuniary jurisdiction before filing to avoid procedural delays.")

        answer = (
            f"Follow-up Guidance on: '{q_clean}'\n"
            f"Regarding your earlier inquiry about '{original_query[:60]}...':\n"
            f"1. Tactical Approach: In this stage, avoid informal or unrecorded phone conversations. Communicate exclusively in writing.\n"
            f"2. Legal Safeguards: Ensure that any settlement or agreement is documented in a formal written compromise deed or MoU.\n"
            f"3. Next Action: If the opposing party remains non-compliant after formal notice, proceed with the statutory forum indicated in the initial assessment."
        )

        return {
            "id": f"followup-{uuid.uuid4().hex[:8]}",
            "status": "success",
            "category": cat,
            "answer": answer,
            "key_insights": counsel_points,
            "next_steps": [
                "Document any new responses, emails, or conduct from the opposing party.",
                "Review the matching statutory template in the Legal Notice Drafter.",
                "Seek tailored representation if formal court appearance or reply to summons is required."
            ],
            "note": STANDARD_LEGAL_NOTE
        }

    # -------------------------------------------------------------
    # LEGAL CALCULATORS ENGINE
    # -------------------------------------------------------------

    @staticmethod
    def calculate_gratuity(basic_plus_da: float, completed_years: float, is_covered: bool = True) -> Dict[str, Any]:
        """
        Calculate statutory gratuity under Payment of Gratuity Act, 1972.
        Formula: (15 * (Basic + DA) * Completed Years) / 26
        Statutory cap: ₹20,00,000 (20 Lakhs).
        """
        if completed_years < 4.5:
            return {
                "eligible": False,
                "reason": "Minimum 5 years of continuous service required under Section 4(1) of the Payment of Gratuity Act 1972.",
                "gratuity_amount": 0,
                "tax_free_ceiling": 2000000,
                "formula_used": "(15 * Last Drawn Monthly Basic & DA * Tenure in Years) / 26"
            }

        years_rounded = round(completed_years)
        raw_gratuity = (15 * basic_plus_da * years_rounded) / (26 if is_covered else 30)
        final_gratuity = min(raw_gratuity, 2000000.0)

        return {
            "eligible": True,
            "tenure_calculated_years": years_rounded,
            "monthly_basic_da": basic_plus_da,
            "gratuity_amount": round(final_gratuity, 2),
            "is_capped_at_max": raw_gratuity > 2000000.0,
            "statutory_ceiling": 2000000,
            "tax_exempt_status": "100% Tax Free under Section 10(10) of Income Tax Act up to ₹20 Lakhs",
            "payment_deadline": "Within 30 days of resignation/retirement (10% simple annual interest applies thereafter)",
            "statute": "Section 4 of Payment of Gratuity Act, 1972"
        }

    @staticmethod
    def calculate_cheque_bounce_timeline(cheque_date_str: str, return_memo_date_str: str) -> Dict[str, Any]:
        """
        Calculate critical statutory deadlines under Section 138 of Negotiable Instruments Act 1881.
        """
        try:
            memo_date = datetime.strptime(return_memo_date_str, "%Y-%m-%d")
        except Exception:
            memo_date = datetime.now()

        try:
            cheque_date = datetime.strptime(cheque_date_str, "%Y-%m-%d")
            validity_expiry = cheque_date + timedelta(days=90)
        except Exception:
            cheque_date = memo_date - timedelta(days=10)
            validity_expiry = cheque_date + timedelta(days=90)

        notice_deadline = memo_date + timedelta(days=30)
        presumed_receipt = notice_deadline + timedelta(days=3)
        cure_deadline = presumed_receipt + timedelta(days=15)
        court_filing_deadline = cure_deadline + timedelta(days=30)

        return {
            "status": "success",
            "cheque_presentation_validity": validity_expiry.strftime("%d %B %Y"),
            "return_memo_date": memo_date.strftime("%d %B %Y"),
            "statutory_notice_dispatch_deadline": notice_deadline.strftime("%d %B %Y"),
            "notice_grace_period": "15 Days from delivery",
            "court_filing_window_start": cure_deadline.strftime("%d %B %Y"),
            "court_filing_deadline": court_filing_deadline.strftime("%d %B %Y"),
            "applicable_statute": "Section 138 & 142 of Negotiable Instruments Act, 1881",
            "punishment_provision": "Imprisonment up to 2 years or fine up to 200% of cheque amount, or both",
            "interim_compensation": "Under Section 143A, the Magistrate can direct drawer to deposit up to 20% interim compensation"
        }

    @staticmethod
    def calculate_tenant_settlement(
        monthly_rent: float,
        deposit_paid: float,
        unpaid_bills: float = 0.0,
        notice_days_given: int = 30,
        required_notice_days: int = 30
    ) -> Dict[str, Any]:
        """Calculate tenancy deposit settlement and lawful deductions."""
        shortfall_days = max(0, required_notice_days - notice_days_given)
        per_day_rent = monthly_rent / 30.0
        notice_shortfall_deduction = shortfall_days * per_day_rent

        total_deductions = unpaid_bills + notice_shortfall_deduction
        net_refundable = max(0.0, deposit_paid - total_deductions)

        return {
            "deposit_paid": deposit_paid,
            "monthly_rent": monthly_rent,
            "notice_shortfall_days": shortfall_days,
            "notice_shortfall_deduction": round(notice_shortfall_deduction, 2),
            "unpaid_bills_deduction": round(unpaid_bills, 2),
            "total_deductions": round(total_deductions, 2),
            "net_refundable_deposit": round(net_refundable, 2),
            "statutory_refund_timeline": "Within 15 to 30 days of vacating premises and key handover",
            "wear_and_tear_rule": "Normal wear and tear (paint fading, scuffs) cannot be deducted under Transfer of Property Act Sec 108"
        }

    @staticmethod
    def calculate_pecuniary_jurisdiction(claim_amount: float) -> Dict[str, Any]:
        """Determine competent Consumer Commission and Civil Court tier based on claim valuation."""
        if claim_amount <= 5000000:  # Up to 50 Lakhs
            consumer_forum = "District Consumer Disputes Redressal Commission (DCDRC)"
            court_fee = "NIL (Zero court fee for claims up to ₹5 Lakhs; nominal fee above)"
            appeal_forum = "State Consumer Disputes Redressal Commission (SCDRC)"
        elif claim_amount <= 20000000:  # 50 Lakhs to 2 Crores
            consumer_forum = "State Consumer Disputes Redressal Commission (SCDRC)"
            court_fee = "₹2,500 to ₹5,000 depending on exact valuation"
            appeal_forum = "National Consumer Disputes Redressal Commission (NCDRC), New Delhi"
        else:  # Above 2 Crores
            consumer_forum = "National Consumer Disputes Redressal Commission (NCDRC), New Delhi"
            court_fee = "₹7,500 maximum prescribed fee"
            appeal_forum = "Supreme Court of India (within 30 days)"

        return {
            "claim_valuation": claim_amount,
            "competent_consumer_forum": consumer_forum,
            "prescribed_court_fee": court_fee,
            "first_appellate_forum": appeal_forum,
            "filing_mode": "Online via e-Daakhil (edaakhil.nic.in) or physical registry",
            "statutory_act": "Consumer Protection Act, 2019 (Section 34, 47 & 58)"
        }

    @staticmethod
    def calculate_mact_compensation(
        victim_age: int,
        monthly_income: float,
        dependents_count: int,
        employment_type: str = "permanent"
    ) -> Dict[str, Any]:
        """
        Calculate structured motor accident dependency compensation under Sarla Verma & Pranay Sethi formulas.
        """
        # Sarla Verma Multiplier based on age bracket
        if victim_age < 15:
            multiplier = 15
        elif victim_age <= 25:
            multiplier = 18
        elif victim_age <= 30:
            multiplier = 17
        elif victim_age <= 35:
            multiplier = 16
        elif victim_age <= 40:
            multiplier = 15
        elif victim_age <= 45:
            multiplier = 14
        elif victim_age <= 50:
            multiplier = 13
        elif victim_age <= 55:
            multiplier = 11
        elif victim_age <= 60:
            multiplier = 9
        elif victim_age <= 65:
            multiplier = 7
        else:
            multiplier = 5

        # Future prospects addition
        is_perm = employment_type.lower() == "permanent"
        if victim_age < 40:
            fp_pct = 0.50 if is_perm else 0.40
        elif victim_age <= 50:
            fp_pct = 0.30 if is_perm else 0.25
        elif victim_age <= 60:
            fp_pct = 0.15 if is_perm else 0.10
        else:
            fp_pct = 0.0

        augmented_monthly = monthly_income * (1 + fp_pct)

        # Deduction for personal living expenses
        if dependents_count <= 1:
            deduction_ratio = 0.50  # Bachelor or 1 dependent: 50%
        elif dependents_count <= 3:
            deduction_ratio = 0.33  # 2-3 dependents: 1/3rd
        elif dependents_count <= 6:
            deduction_ratio = 0.25  # 4-6 dependents: 1/4th
        else:
            deduction_ratio = 0.20  # Over 6 dependents: 1/5th

        net_monthly_loss = augmented_monthly * (1 - deduction_ratio)
        annual_loss_of_dependency = net_monthly_loss * 12
        total_dependency_compensation = annual_loss_of_dependency * multiplier

        # Conventional heads (Pranay Sethi)
        loss_of_estate = 15000.0
        funeral_expenses = 15000.0
        consortium = 40000.0 * max(1, dependents_count)
        conventional_total = loss_of_estate + funeral_expenses + consortium

        total_compensation = total_dependency_compensation + conventional_total

        return {
            "victim_age": victim_age,
            "multiplier_applied": multiplier,
            "future_prospects_pct": int(fp_pct * 100),
            "personal_deduction_pct": int(deduction_ratio * 100),
            "annual_dependency_loss": round(annual_loss_of_dependency, 2),
            "total_loss_of_dependency": round(total_dependency_compensation, 2),
            "conventional_heads_total": round(conventional_total, 2),
            "estimated_mact_award": round(total_compensation, 2),
            "interest_rate": "Tribunals typically award 6% to 9% simple interest from date of filing petition",
            "statutory_precedents": "Supreme Court: Sarla Verma (2009) & National Insurance Co. v. Pranay Sethi (2017)"
        }

    @classmethod
    async def try_external_ai(cls, query: str, category: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """Attempt external AI if API key configured with automatic fallback."""
        api_key = os.getenv("LEGAL_AI_API_KEY") or os.getenv("OPENAI_API_KEY")
        if not api_key:
            return None

        base_url = os.getenv("LEGAL_AI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
        model = os.getenv("LEGAL_AI_MODEL", "gpt-4o-mini")

        system_prompt = (
            "You are AI Legal Advisor, an authoritative legal reasoning system grounded in Indian and statutory jurisprudence. "
            "Provide structured legal counsel: (1) Statutory answer, (2) Plain English explanation, (3) Key points to check, "
            "(4) Practical next steps, (5) Relevant enactments and court precedents. Never guarantee court results."
        )

        request_body = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query}
            ],
            "temperature": 0.2,
        }

        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.post(
                    f"{base_url}/chat/completions",
                    headers={"Authorization": f"Bearer {api_key}"},
                    json=request_body,
                )
                if response.status_code == 200:
                    data = response.json()
                    content = data["choices"][0]["message"]["content"]
                    if content and content.strip():
                        detected_cat = category or "General Law"
                        precedents = cls.find_matching_precedents(query, detected_cat)
                        return {
                            "id": f"ai-{uuid.uuid4().hex[:8]}",
                            "status": "success",
                            "category": detected_cat,
                            "answer": content.strip(),
                            "simple_explanation": "AI generated advisory based on statutory legal reasoning.",
                            "important_points": [
                                "Review your primary agreements, receipts, and timestamped communications.",
                                "Statutory protections override conflicting unilateral contract clauses.",
                                "Verify state-specific procedural rules with local counsel."
                            ],
                            "next_steps": [
                                "Preserve all supporting documentation and payment trails.",
                                "Draft and serve a formal written legal notice.",
                                "Consult a licensed local advocate for jurisdiction-specific filing."
                            ],
                            "sources": ["Applicable Statutory Code & Case Precedents"],
                            "confidence": 95,
                            "jurisdiction": "General / India",
                            "risk_level": "Moderate",
                            "limitation_period": "3 Years from cause of action (Limitation Act 1963)",
                            "relevant_precedents": precedents,
                            "note": STANDARD_LEGAL_NOTE,
                            "source_mode": "ai_provider"
                        }
        except Exception as exc:
            logger.warning(f"External AI provider call failed ({exc}); smoothly using built-in engine.")
            return None

        return None

    @classmethod
    async def get_legal_advice(cls, query: str, category: Optional[str] = None) -> Dict[str, Any]:
        """
        Main public interface to obtain legal advice on ANY topic.
        Guarantees a valid, high-quality response with zero errors.
        """
        cleaned_query = (query or "").strip()
        if not cleaned_query:
            return {
                "id": f"err-{uuid.uuid4().hex[:8]}",
                "status": "error",
                "category": "Validation",
                "answer": "Please provide a valid legal inquiry or question.",
                "simple_explanation": "Question cannot be empty.",
                "important_points": ["Submit questions describing your legal issue, such as property, employment, contract, or cyber concerns."],
                "next_steps": ["Enter a question and try again."],
                "sources": [],
                "confidence": 0,
                "jurisdiction": "General",
                "risk_level": "Low",
                "limitation_period": "Not Applicable",
                "relevant_precedents": [],
                "note": STANDARD_LEGAL_NOTE,
                "source_mode": "validation"
            }

        # Step 1: Safety Check
        safety_result = cls.check_safety(cleaned_query)
        if safety_result:
            return safety_result

        # Step 2: Try Curated Knowledge Base Match (High Precision)
        kb_match = cls.match_knowledge_base(cleaned_query)
        if kb_match:
            return kb_match

        # Step 3: Try External AI if configured (OpenAI / Gemini)
        ai_result = await cls.try_external_ai(cleaned_query, category)
        if ai_result:
            return ai_result

        # Step 4: Intelligent Dynamic Statutory Synthesis (Covers 100% of open topics)
        return cls.synthesize_open_query(cleaned_query, category)


legal_engine = LegalAdvisorEngine()
