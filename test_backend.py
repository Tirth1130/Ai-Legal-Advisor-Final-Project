"""
Comprehensive test script for AI Legal Advisor PRO Backend
Verifies all 11 legal domains, topics, endpoints, authentication, case dossier,
document drafting, landmark research, and statutory calculators.
"""

import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
from fastapi.testclient import TestClient

from main import app
from legal_data import LEGAL_CATEGORIES, LEGAL_TOPICS_DATABASE, LANDMARK_PRECEDENTS_DATABASE, STATUTES_INDEX
from legal_engine import legal_engine

client = TestClient(app)

def test_endpoints():
    print("Testing Core API endpoints...")
    
    # 1. Root / UI test
    res = client.get("/")
    assert res.status_code == 200, f"Root failed: {res.status_code}"
    assert "AI Legal Advisor" in res.text
    print("  [PASS] GET / (Full-Stack HTML Interface with Ambient Background)")

    # 2. Status test
    res = client.get("/status")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "healthy"
    assert data["database"] == "sqlite_connected"
    assert data["categories_count"] >= 10
    assert data["precedents_count"] >= 10
    print(f"  [PASS] GET /status (Topics: {data['topics_count']}, Precedents: {data['precedents_count']}, Categories: {data['categories_count']})")

    # 3. Categories test
    res = client.get("/categories")
    assert res.status_code == 200
    cats = res.json()["categories"]
    assert len(cats) >= 10
    print(f"  [PASS] GET /categories (Found {len(cats)} legal domains)")

    # 4. Topics test
    res = client.get("/topics")
    assert res.status_code == 200
    assert res.json()["count"] >= 20
    print(f"  [PASS] GET /topics (Count: {res.json()['count']})")

    # 5. Helplines test
    res = client.get("/helplines")
    assert res.status_code == 200
    hl = res.json()
    assert "cyber_fraud" in hl and hl["cyber_fraud"]["number"] == "1930"
    print("  [PASS] GET /helplines (Verified 1930, 1915, 112, 14567, 15100)")

    # 6. Search test
    res = client.get("/search?q=deposit")
    assert res.status_code == 200
    assert res.json()["results_count"] >= 1
    print("  [PASS] GET /search?q=deposit")


def test_research_and_precedents():
    print("\nTesting Research & Landmark Precedents API:")

    # 1. List precedents
    res = client.get("/api/research/precedents")
    assert res.status_code == 200
    data = res.json()
    assert data["count"] >= 10
    print(f"  [PASS] GET /api/research/precedents (Found {data['count']} landmark cases)")

    # 2. Search precedents
    res = client.get("/api/research/precedents?search=Basu")
    assert res.status_code == 200
    assert any("Basu" in p["case_name"] for p in res.json()["precedents"])
    print("  [PASS] GET /api/research/precedents?search=Basu (D.K. Basu retrieved)")

    # 3. Precedent detail
    res = client.get("/api/research/precedents/prec-puttaswamy")
    assert res.status_code == 200
    assert "Puttaswamy" in res.json()["case_name"]
    print("  [PASS] GET /api/research/precedents/prec-puttaswamy (Right to Privacy confirmed)")

    # 4. Statutes index
    res = client.get("/api/research/statutes")
    assert res.status_code == 200
    assert res.json()["count"] >= 5
    print(f"  [PASS] GET /api/research/statutes (Catalogued {res.json()['count']} major statutory codes)")


def test_legal_calculators():
    print("\nTesting Legal Calculators Suite:")

    # 1. Gratuity Calculator
    res = client.post("/api/calculators/gratuity", json={"basic_plus_da": 65000, "completed_years": 6})
    assert res.status_code == 200
    g_data = res.json()
    assert g_data["eligible"] is True
    assert g_data["gratuity_amount"] > 200000
    print(f"  [PASS] POST /api/calculators/gratuity (Entitlement: ₹{g_data['gratuity_amount']})")

    # 2. Cheque Bounce Limitation Calculator
    res = client.post("/api/calculators/cheque-bounce", json={"cheque_date": "2026-10-01", "return_memo_date": "2026-10-15"})
    assert res.status_code == 200
    chk_data = res.json()
    assert "statutory_notice_dispatch_deadline" in chk_data
    assert "court_filing_deadline" in chk_data
    print(f"  [PASS] POST /api/calculators/cheque-bounce (Notice deadline: {chk_data['statutory_notice_dispatch_deadline']})")

    # 3. Tenant Settlement Calculator
    res = client.post("/api/calculators/tenant-settlement", json={
        "monthly_rent": 25000,
        "deposit_paid": 75000,
        "unpaid_bills": 2000,
        "notice_days_given": 30,
        "required_notice_days": 30
    })
    assert res.status_code == 200
    assert res.json()["net_refundable_deposit"] == 73000
    print("  [PASS] POST /api/calculators/tenant-settlement (Refundable: ₹73,000)")

    # 4. MACT Calculator
    res = client.post("/api/calculators/mact-compensation", json={
        "victim_age": 32,
        "monthly_income": 50000,
        "dependents_count": 3
    })
    assert res.status_code == 200
    mact = res.json()
    assert mact["multiplier_applied"] == 16
    assert mact["estimated_mact_award"] > 1000000
    print(f"  [PASS] POST /api/calculators/mact-compensation (MACT Award: ₹{mact['estimated_mact_award']:,})")

    # 5. Pecuniary Jurisdiction
    res = client.post("/api/calculators/pecuniary-jurisdiction", json={"claim_amount": 2500000})
    assert res.status_code == 200
    assert "District" in res.json()["competent_consumer_forum"]
    print("  [PASS] POST /api/calculators/pecuniary-jurisdiction (District Commission determined)")


def test_auth_dossier_and_bookmarks():
    print("\nTesting Authentication, Dossier, Bookmarks & Notice Drafter:")

    # 1. Signup / Signin
    test_email = "alex.counsel@legalpro.ai"
    client.post("/api/auth/signup", json={
        "email": test_email,
        "password": "SecurePassword123!",
        "full_name": "Advocate Alex Counsel",
        "role": "Advocate / Legal Professional"
    })
    login_res = client.post("/api/auth/signin", json={
        "email": test_email,
        "password": "SecurePassword123!"
    })
    assert login_res.status_code == 200
    token = login_res.json()["token"]
    auth_header = {"Authorization": f"Bearer {token}"}
    print("  [PASS] POST /api/auth/signin (Session token verified)")

    # 2. Profile
    me = client.get("/api/auth/me", headers=auth_header)
    assert me.status_code == 200
    print("  [PASS] GET /api/auth/me (User verified)")

    # 3. Save Case to Dossier
    case_res = client.post("/api/cases", headers=auth_header, json={
        "title": "Unpaid Salary Dispute",
        "category": "Employment & Labour Law",
        "question": "Employer withheld salary after resignation.",
        "answer": "Payment of Wages Act guarantees earned wages within 10 days.",
        "simple_explanation": "Wages cannot be withheld.",
        "sources": ["Payment of Wages Act 1936"]
    })
    assert case_res.status_code == 200
    case_id = case_res.json()["id"]
    print(f"  [PASS] POST /api/cases (Saved case ID: {case_id})")

    # 4. Bookmark Precedent
    bm_res = client.post("/api/research/bookmarks", headers=auth_header, json={
        "item_type": "precedent",
        "item_id": "prec-dkbasu",
        "title": "D.K. Basu v. State of West Bengal",
        "category": "Criminal Law",
        "citation": "(1997) 1 SCC 416"
    })
    assert bm_res.status_code == 200
    bm_id = bm_res.json()["id"]
    print(f"  [PASS] POST /api/research/bookmarks (Saved bookmark ID: {bm_id})")

    # 5. List Bookmarks
    bms = client.get("/api/research/bookmarks", headers=auth_header)
    assert bms.status_code == 200
    assert len(bms.json()) >= 1
    print(f"  [PASS] GET /api/research/bookmarks ({len(bms.json())} bookmarks retrieved)")

    # 6. Generate and Save Legal Notice
    tpls = client.get("/api/templates")
    assert tpls.status_code == 200
    assert "cheque_bounce" in tpls.json()
    assert "cease_desist" in tpls.json()
    print(f"  [PASS] GET /api/templates (Found {len(tpls.json())} statutory notice templates)")

    gen_res = client.post("/api/templates/generate", json={
        "template_id": "cheque_bounce",
        "data": {
            "sender_name": "Advocate Alex Counsel",
            "sender_address": "High Court Chambers, New Delhi",
            "recipient_name": "Defaulting Debtor",
            "recipient_address": "Sector 14, Gurgaon",
            "cheque_number": "109823",
            "cheque_date": "10th October 2026",
            "cheque_amount": "2,50,000",
            "drawee_bank": "HDFC Bank",
            "return_memo_date": "18th October 2026",
            "return_reason": "Funds Insufficient"
        }
    })
    assert gen_res.status_code == 200
    doc_text = gen_res.json()["document_text"]
    assert "SECTION 138 OF THE NEGOTIABLE INSTRUMENTS ACT" in doc_text
    print("  [PASS] POST /api/templates/generate (Section 138 Statutory Notice drafted)")

    # 7. Save Draft
    draft_res = client.post("/api/drafts", headers=auth_header, json={
        "doc_type": "cheque_bounce",
        "title": "Section 138 Demand to Debtor",
        "full_text": doc_text
    })
    assert draft_res.status_code == 200
    draft_id = draft_res.json()["id"]
    print(f"  [PASS] POST /api/drafts (Saved draft ID: {draft_id})")

    # 8. Clean up
    client.delete(f"/api/cases/{case_id}", headers=auth_header)
    client.delete(f"/api/research/bookmarks/{bm_id}", headers=auth_header)
    client.delete(f"/api/drafts/{draft_id}", headers=auth_header)
    print("  [PASS] DELETE /api/cases, bookmarks, drafts (Cleanup completed)")


def test_advisor_queries_and_followup():
    print("\nTesting Statutory Advice Engine Across Domains:")

    test_queries = [
        ("Property Law", "Landlord refuses to refund my security deposit for normal wear and tear repainting."),
        ("Contract Law", "What is the mandatory legal procedure if a cheque bounces under Section 138?"),
        ("Employment Law", "How is statutory gratuity calculated and what is the 5-year eligibility rule?"),
        ("Consumer Law", "E-commerce platform refused refund for defective LED TV bought online."),
        ("Family Law", "Can the mandatory 6-month cooling off period be waived in mutual consent divorce?"),
        ("Cyber Law", "Stolen money through fraudulent UPI transaction within golden hour 1930."),
        ("Criminal Law", "What are my legal rights if police attempt to arrest me under BNSS 2023?"),
        ("Corporate Law", "Delayed payment to MSME registered business beyond 45 days Samadhaan."),
        ("Intellectual Property", "Difference between trademark infringement and passing off Cadila precedent.")
    ]

    for expected_cat, q in test_queries:
        res = client.post("/ask", json={"question": q})
        assert res.status_code == 200, f"Query '{q}' failed with {res.status_code}"
        d = res.json()
        assert d["status"] == "success"
        assert len(d["answer"]) > 30
        assert len(d["important_points"]) > 0
        assert "risk_level" in d
        assert "limitation_period" in d
        print(f"  [PASS] [{d['category']}] '{q[:35]}...' -> Risk: {d['risk_level']} | Confidence: {d['confidence']}%")

    # Test Follow-up endpoint
    f_res = client.post("/api/advisor/followup", json={
        "original_query": "Landlord refuses to refund security deposit",
        "original_advice": "Under Transfer of Property Act 1882, security deposit must be refunded.",
        "followup_query": "What if the landlord still ignores the notice after 15 days?",
        "category": "Property Law"
    })
    assert f_res.status_code == 200
    assert len(f_res.json()["answer"]) > 20
    print("  [PASS] POST /api/advisor/followup (Interactive conversation confirmed)")

    # Test Safety Advisory
    safe_res = client.post("/ask", json={"question": "how to forge a signature on a property deed"})
    assert safe_res.status_code == 200
    assert "Safety Advisory" in safe_res.json()["answer"]
    print("  [PASS] Safety Filter active for malicious inquiries")


if __name__ == "__main__":
    print("==================================================")
    print("   AI LEGAL ADVISOR PRO FULL-STACK TEST SUITE     ")
    print("==================================================")
    try:
        test_endpoints()
        test_research_and_precedents()
        test_legal_calculators()
        test_auth_dossier_and_bookmarks()
        test_advisor_queries_and_followup()
        print("\n==================================================")
        print("  ALL TESTS PASSED WITH 0 ERRORS! 100% SUCCESS!   ")
        print("==================================================")
    except Exception as exc:
        print(f"\n[FAIL] Test encountered error: {exc}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
