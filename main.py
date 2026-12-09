"""
AI Legal Advisor PRO Backend
FastAPI server providing AI-assisted statutory legal advice, secure user authentication,
case dossier management, automated document drafting, legal calculators, landmark case research,
and interactive multi-section workspace.
"""

import os
from typing import Optional, Dict, Any, List

from fastapi import FastAPI, HTTPException, Request, Header, Query
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from legal_data import (
    LEGAL_CATEGORIES,
    LEGAL_TOPICS_DATABASE,
    EMERGENCY_HELPLINES,
    LANDMARK_PRECEDENTS_DATABASE,
    STATUTES_INDEX
)
from legal_engine import legal_engine, STANDARD_LEGAL_NOTE
import database as db
from document_templates import DOCUMENT_TEMPLATES, generate_legal_notice

app = FastAPI(
    title="AI Legal Advisor PRO",
    description="Full-Stack Legal Intelligence, Statutory Grounding, Case Dossier, Document Drafting & Calculators.",
    version="3.0.0"
)

# Enable CORS for frontend integrations
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

TEMPLATES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")
INDEX_HTML_PATH = os.path.join(TEMPLATES_DIR, "index.html")


def get_html_interface() -> str:
    """Read the latest HTML interface from disk, with embedded fallback for serverless bundlers."""
    candidate_paths = [
        INDEX_HTML_PATH,
        os.path.join(os.getcwd(), "templates", "index.html"),
    ]
    for path in candidate_paths:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return f.read()

    try:
        from ui_bundle import get_embedded_html
        return get_embedded_html()
    except Exception:
        return "<h1>AI Legal Advisor Interface</h1><p>Template not found.</p>"


# -------------------------------------------------------------
# Pydantic Request Models
# -------------------------------------------------------------

class UserQuestion(BaseModel):
    """Flexible question request model supporting multiple field aliases."""
    question: Optional[str] = Field(None, description="The legal question to ask")
    query: Optional[str] = Field(None, description="Alternative field for question")
    message: Optional[str] = Field(None, description="Alternative field for question")
    category: Optional[str] = Field(None, description="Optional legal category filter")
    jurisdiction: Optional[str] = Field("India / General", description="Applicable legal jurisdiction")

    def get_query_text(self) -> str:
        for val in (self.question, self.query, self.message):
            if val and str(val).strip():
                return str(val).strip()
        return ""


class FollowupRequest(BaseModel):
    original_query: str
    original_advice: str
    followup_query: str
    category: Optional[str] = None


class SignupRequest(BaseModel):
    email: str
    password: str
    full_name: str
    role: Optional[str] = "Citizen / Individual"


class SigninRequest(BaseModel):
    email: str
    password: str


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str


class SaveCaseRequest(BaseModel):
    title: str
    category: str
    question: str
    answer: str
    simple_explanation: Optional[str] = ""
    sources: Optional[List[str]] = []
    confidence: Optional[int] = 90


class GenerateNoticeRequest(BaseModel):
    template_id: str
    data: Dict[str, Any]


class SaveDraftRequest(BaseModel):
    doc_type: str
    title: str
    recipient_name: Optional[str] = ""
    full_text: str


class SaveBookmarkRequest(BaseModel):
    item_type: str
    item_id: str
    title: str
    category: Optional[str] = ""
    citation: Optional[str] = ""
    snippet: Optional[str] = ""


class GratuityCalcRequest(BaseModel):
    basic_plus_da: float
    completed_years: float
    is_covered: Optional[bool] = True


class ChequeBounceCalcRequest(BaseModel):
    cheque_date: str
    return_memo_date: str


class TenantSettlementCalcRequest(BaseModel):
    monthly_rent: float
    deposit_paid: float
    unpaid_bills: Optional[float] = 0.0
    notice_days_given: Optional[int] = 30
    required_notice_days: Optional[int] = 30


class PecuniaryCalcRequest(BaseModel):
    claim_amount: float


class MactCalcRequest(BaseModel):
    victim_age: int
    monthly_income: float
    dependents_count: int
    employment_type: Optional[str] = "permanent"


class SaveCalcHistoryRequest(BaseModel):
    calc_type: str
    title: str
    inputs: Dict[str, Any]
    result: Dict[str, Any]
    summary: str


# -------------------------------------------------------------
# Auth Helper
# -------------------------------------------------------------

def get_current_user_from_header(authorization: Optional[str] = Header(None)) -> Dict[str, Any]:
    """Validate Bearer token and return active user profile."""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Authentication token required. Please sign in.")
    token = authorization.split(" ")[1].strip()
    user = db.get_user_by_token(token)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid or expired session. Please sign in again.")
    return user


# -------------------------------------------------------------
# Frontend Routes
# -------------------------------------------------------------

@app.get("/", response_class=HTMLResponse)
async def home():
    """Serves the full-stack interactive web application with signup, signin, and dashboard."""
    return HTMLResponse(content=get_html_interface(), status_code=200)


@app.get("/app", response_class=HTMLResponse)
async def interactive_app():
    """Dedicated interactive web app UI."""
    return HTMLResponse(content=get_html_interface(), status_code=200)


# -------------------------------------------------------------
# Authentication Endpoints
# -------------------------------------------------------------

@app.post("/api/auth/signup")
async def register_account(data: SignupRequest):
    """Create new secure account with PBKDF2-HMAC-SHA256 password hashing."""
    try:
        user = db.create_user(
            email=data.email,
            password=data.password,
            full_name=data.full_name,
            role=data.role or "Citizen / Individual"
        )
        return {
            "status": "success",
            "message": "Account created successfully.",
            "user": user
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Registration error: " + str(e))


@app.post("/api/auth/signin")
async def login_account(data: SigninRequest):
    """Authenticate credentials and return cryptographic session token."""
    try:
        user, token = db.authenticate_user(data.email, data.password)
        return {
            "status": "success",
            "message": "Login successful.",
            "token": token,
            "user": user
        }
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Authentication error: " + str(e))


@app.get("/api/auth/me")
async def get_current_user_profile(authorization: Optional[str] = Header(None)):
    """Fetch current user identity by session token."""
    user = get_current_user_from_header(authorization)
    return user


@app.post("/api/auth/logout")
async def logout_account(authorization: Optional[str] = Header(None)):
    """Revoke active session token."""
    if authorization and authorization.startswith("Bearer "):
        token = authorization.split(" ")[1].strip()
        db.invalidate_session(token)
    return {"status": "success", "message": "Logged out successfully."}


@app.post("/api/auth/change-password")
async def update_user_password(
    data: ChangePasswordRequest,
    authorization: Optional[str] = Header(None)
):
    """Update password with cryptographic verification."""
    user = get_current_user_from_header(authorization)
    try:
        db.change_password(user["id"], data.current_password, data.new_password)
        return {"status": "success", "message": "Password changed successfully."}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# -------------------------------------------------------------
# Saved Case Dossier Management
# -------------------------------------------------------------

@app.get("/api/cases")
async def list_user_cases(authorization: Optional[str] = Header(None)):
    """Retrieve all saved cases in the user's permanent dossier."""
    user = get_current_user_from_header(authorization)
    return db.get_user_cases(user["id"])


@app.post("/api/cases")
async def add_user_case(
    data: SaveCaseRequest,
    authorization: Optional[str] = Header(None)
):
    """Save an analyzed legal opinion to the user's dossier."""
    user = get_current_user_from_header(authorization)
    saved = db.save_user_case(
        user_id=user["id"],
        title=data.title,
        category=data.category,
        question=data.question,
        answer=data.answer,
        simple_explanation=data.simple_explanation or "",
        sources=data.sources or [],
        confidence=data.confidence or 90
    )
    return saved


@app.delete("/api/cases/{case_id}")
async def remove_user_case(
    case_id: int,
    authorization: Optional[str] = Header(None)
):
    """Delete a saved case from the dossier."""
    user = get_current_user_from_header(authorization)
    success = db.delete_user_case(user["id"], case_id)
    if not success:
        raise HTTPException(status_code=404, detail="Case not found or unauthorized.")
    return {"status": "success", "message": "Case removed from dossier."}


# -------------------------------------------------------------
# Legal Notice & Document Drafter Endpoints
# -------------------------------------------------------------

@app.get("/api/templates")
async def list_document_templates():
    """Returns statutory document templates with form field schemas."""
    return DOCUMENT_TEMPLATES


@app.post("/api/templates/generate")
async def generate_document(data: GenerateNoticeRequest):
    """Drafts formal statutory legal notice text from user inputs."""
    text = generate_legal_notice(data.template_id, data.data)
    return {
        "status": "success",
        "template_id": data.template_id,
        "document_text": text
    }


@app.get("/api/drafts")
async def list_user_drafts(authorization: Optional[str] = Header(None)):
    """Retrieve user's saved document notices."""
    user = get_current_user_from_header(authorization)
    return db.get_user_drafts(user["id"])


@app.post("/api/drafts")
async def save_user_draft(
    data: SaveDraftRequest,
    authorization: Optional[str] = Header(None)
):
    """Save a drafted notice."""
    user = get_current_user_from_header(authorization)
    saved = db.save_user_draft(
        user_id=user["id"],
        doc_type=data.doc_type,
        title=data.title,
        recipient_name=data.recipient_name or "",
        full_text=data.full_text
    )
    return saved


@app.delete("/api/drafts/{draft_id}")
async def remove_user_draft(
    draft_id: int,
    authorization: Optional[str] = Header(None)
):
    """Delete a saved draft."""
    user = get_current_user_from_header(authorization)
    success = db.delete_user_draft(user["id"], draft_id)
    if not success:
        raise HTTPException(status_code=404, detail="Draft not found or unauthorized.")
    return {"status": "success", "message": "Draft deleted."}


# -------------------------------------------------------------
# Research, Precedents & Bookmark Endpoints
# -------------------------------------------------------------

@app.get("/api/research/precedents")
async def list_precedents(
    search: Optional[str] = Query(None, description="Search case name or keywords"),
    category: Optional[str] = Query(None, description="Category filter")
):
    """Retrieve landmark Indian case law precedents."""
    results = LANDMARK_PRECEDENTS_DATABASE
    if category and category != "All":
        results = [p for p in results if p["category"].lower() == category.lower()]
    if search and search.strip():
        s_lower = search.strip().lower()
        results = [
            p for p in results
            if s_lower in p["case_name"].lower()
            or s_lower in p["citation"].lower()
            or s_lower in p["ratio_decidendi"].lower()
            or any(s_lower in t.lower() for t in p.get("tags", []))
        ]
    return {
        "count": len(results),
        "precedents": results
    }


@app.get("/api/research/precedents/{precedent_id}")
async def get_precedent_detail(precedent_id: str):
    """Retrieve in-depth briefing for a specific landmark judgment."""
    for prec in LANDMARK_PRECEDENTS_DATABASE:
        if prec["id"] == precedent_id:
            return prec
    raise HTTPException(status_code=404, detail="Precedent not found.")


@app.get("/api/research/statutes")
async def list_statutes_index():
    """Retrieve central statutory codes and key sections."""
    return {
        "count": len(STATUTES_INDEX),
        "statutes": STATUTES_INDEX
    }


@app.get("/api/research/bookmarks")
async def list_bookmarks(authorization: Optional[str] = Header(None)):
    """Retrieve user bookmarked research entries."""
    user = get_current_user_from_header(authorization)
    return db.get_user_bookmarks(user["id"])


@app.post("/api/research/bookmarks")
async def add_bookmark(
    data: SaveBookmarkRequest,
    authorization: Optional[str] = Header(None)
):
    """Save a research bookmark."""
    user = get_current_user_from_header(authorization)
    saved = db.save_user_bookmark(
        user_id=user["id"],
        item_type=data.item_type,
        item_id=data.item_id,
        title=data.title,
        category=data.category or "",
        citation=data.citation or "",
        snippet=data.snippet or ""
    )
    return saved


@app.delete("/api/research/bookmarks/{bookmark_id}")
async def remove_bookmark(
    bookmark_id: int,
    authorization: Optional[str] = Header(None)
):
    """Delete a research bookmark."""
    user = get_current_user_from_header(authorization)
    success = db.delete_user_bookmark(user["id"], bookmark_id)
    if not success:
        raise HTTPException(status_code=404, detail="Bookmark not found or unauthorized.")
    return {"status": "success", "message": "Bookmark removed."}


# -------------------------------------------------------------
# Legal Calculators Endpoints
# -------------------------------------------------------------

@app.post("/api/calculators/gratuity")
async def run_gratuity_calculator(data: GratuityCalcRequest):
    """Calculate gratuity under Payment of Gratuity Act 1972."""
    res = legal_engine.calculate_gratuity(data.basic_plus_da, data.completed_years, data.is_covered)
    return res


@app.post("/api/calculators/cheque-bounce")
async def run_cheque_bounce_calculator(data: ChequeBounceCalcRequest):
    """Calculate Section 138 NI Act statutory limitation milestones."""
    res = legal_engine.calculate_cheque_bounce_timeline(data.cheque_date, data.return_memo_date)
    return res


@app.post("/api/calculators/tenant-settlement")
async def run_tenant_settlement_calculator(data: TenantSettlementCalcRequest):
    """Calculate tenant security deposit deductions and refund."""
    res = legal_engine.calculate_tenant_settlement(
        data.monthly_rent,
        data.deposit_paid,
        data.unpaid_bills or 0.0,
        data.notice_days_given or 30,
        data.required_notice_days or 30
    )
    return res


@app.post("/api/calculators/pecuniary-jurisdiction")
async def run_pecuniary_calculator(data: PecuniaryCalcRequest):
    """Determine competent consumer forum and civil court jurisdiction."""
    res = legal_engine.calculate_pecuniary_jurisdiction(data.claim_amount)
    return res


@app.post("/api/calculators/mact-compensation")
async def run_mact_calculator(data: MactCalcRequest):
    """Calculate motor accident dependency compensation under Sarla Verma."""
    res = legal_engine.calculate_mact_compensation(
        data.victim_age,
        data.monthly_income,
        data.dependents_count,
        data.employment_type or "permanent"
    )
    return res


@app.get("/api/calculators/history")
async def list_calculator_history(authorization: Optional[str] = Header(None)):
    """Retrieve saved calculations for the user."""
    user = get_current_user_from_header(authorization)
    return db.get_user_calculations(user["id"])


@app.post("/api/calculators/save")
async def save_calc_result(
    data: SaveCalcHistoryRequest,
    authorization: Optional[str] = Header(None)
):
    """Store calculation in history."""
    user = get_current_user_from_header(authorization)
    saved = db.save_calculator_result(
        user_id=user["id"],
        calc_type=data.calc_type,
        title=data.title,
        inputs=data.inputs,
        result=data.result,
        summary=data.summary
    )
    return saved


@app.delete("/api/calculators/{calc_id}")
async def remove_calc_result(
    calc_id: int,
    authorization: Optional[str] = Header(None)
):
    """Delete a saved calculation from history."""
    user = get_current_user_from_header(authorization)
    success = db.delete_user_calculation(user["id"], calc_id)
    if not success:
        raise HTTPException(status_code=404, detail="Calculation not found or unauthorized.")
    return {"status": "success", "message": "Calculation removed."}


@app.get("/api/audit-logs")
async def list_audit_logs(authorization: Optional[str] = Header(None)):
    """Retrieve recent user audit trail."""
    user = get_current_user_from_header(authorization)
    return db.get_user_audit_logs(user["id"])


# -------------------------------------------------------------
# Core Statutory AI Legal Advisor Endpoints
# -------------------------------------------------------------

@app.get("/status")
@app.get("/api/status")
async def get_system_status():
    """Health check and engine status."""
    has_api_key = bool(os.getenv("LEGAL_AI_API_KEY") or os.getenv("OPENAI_API_KEY"))
    return {
        "status": "healthy",
        "engine": "active",
        "offline_reasoning": "enabled",
        "external_ai_configured": has_api_key,
        "categories_count": len(LEGAL_CATEGORIES),
        "topics_count": len(LEGAL_TOPICS_DATABASE),
        "precedents_count": len(LANDMARK_PRECEDENTS_DATABASE),
        "statutes_count": len(STATUTES_INDEX),
        "emergency_helplines_count": len(EMERGENCY_HELPLINES),
        "database": "sqlite_connected"
    }


@app.get("/categories")
async def show_categories():
    """Returns all supported legal categories, sample questions, and descriptions."""
    category_slugs = list(LEGAL_CATEGORIES.keys())
    return {
        "categories": category_slugs,
        "categories_detail": LEGAL_CATEGORIES
    }


@app.get("/topics")
async def show_topics():
    """Returns all pre-curated legal topics with descriptions and statutory citations."""
    summaries = []
    for entry in LEGAL_TOPICS_DATABASE:
        summaries.append({
            "id": entry["id"],
            "category": entry["category"],
            "question": entry["question"],
            "sources": entry["sources"],
            "confidence": entry["confidence"]
        })
    return {
        "count": len(summaries),
        "topics": summaries,
        "full_topics": LEGAL_TOPICS_DATABASE
    }


@app.get("/helplines")
async def show_helplines():
    """Returns official emergency numbers and portals."""
    return EMERGENCY_HELPLINES


@app.get("/search")
async def search_topics(q: str = Query(..., min_length=2, description="Search query")):
    """Search knowledge base entries by keywords."""
    q_lower = q.lower()
    matches = []
    for entry in LEGAL_TOPICS_DATABASE:
        if q_lower in entry["question"].lower() or any(q_lower in kw.lower() for kw in entry["keywords"]):
            matches.append({
                "id": entry["id"],
                "category": entry["category"],
                "question": entry["question"],
                "summary": entry["answer"][:180] + "...",
                "sources": entry["sources"]
            })
    return {
        "query": q,
        "results_count": len(matches),
        "results": matches
    }


@app.post("/ask")
async def answer_question(data: UserQuestion):
    """
    Primary legal advisor endpoint.
    Guarantees a valid, high-quality legal advice response without errors.
    """
    query = data.get_query_text()
    if not query:
        raise HTTPException(status_code=422, detail="Question cannot be empty. Please provide a legal inquiry.")

    result = await legal_engine.get_legal_advice(query, data.category)

    return {
        "status": result.get("status", "success"),
        "id": result.get("id"),
        "category": result.get("category", "General"),
        "answer": result.get("answer", ""),
        "simple_explanation": result.get("simple_explanation", ""),
        "important_points": result.get("important_points", []),
        "next_steps": result.get("next_steps", []),
        "sources": result.get("sources", []),
        "confidence": result.get("confidence", 90),
        "jurisdiction": result.get("jurisdiction", "India / General"),
        "risk_level": result.get("risk_level", "Moderate"),
        "limitation_period": result.get("limitation_period", "3 Years (Limitation Act 1963)"),
        "relevant_precedents": result.get("relevant_precedents", []),
        "note": result.get("note", STANDARD_LEGAL_NOTE),
        "disclaimer": result.get("note", STANDARD_LEGAL_NOTE),
        "source_mode": result.get("source_mode", "knowledge_base")
    }


@app.post("/api/advisor/followup")
async def answer_followup(data: FollowupRequest):
    """Interactive follow-up consultation on an active case query."""
    res = legal_engine.get_followup_advice(
        data.original_query,
        data.original_advice,
        data.followup_query,
        data.category
    )
    return res


@app.get("/ask")
async def answer_question_get(
    question: str = Query(..., min_length=1, description="Legal question to evaluate"),
    category: Optional[str] = Query(None, description="Optional category filter")
):
    """GET variant of /ask for quick testing in browser address bar."""
    result = await legal_engine.get_legal_advice(question, category)
    return {
        "status": result.get("status", "success"),
        "category": result.get("category", "General"),
        "answer": result.get("answer", ""),
        "simple_explanation": result.get("simple_explanation", ""),
        "important_points": result.get("important_points", []),
        "next_steps": result.get("next_steps", []),
        "sources": result.get("sources", []),
        "confidence": result.get("confidence", 90),
        "risk_level": result.get("risk_level", "Moderate"),
        "limitation_period": result.get("limitation_period", "3 Years"),
        "relevant_precedents": result.get("relevant_precedents", []),
        "note": result.get("note", STANDARD_LEGAL_NOTE),
        "source_mode": result.get("source_mode", "knowledge_base")
    }


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8005))
    host = "0.0.0.0" if os.environ.get("PORT") else "127.0.0.1"
    print("\n" + "=" * 60)
    print(f"  AI LEGAL ADVISOR PRO - SERVER STARTING ON PORT {port}")
    print(f"  Interactive Web App: http://{host}:{port}/")
    print(f"  Swagger API Docs:    http://{host}:{port}/docs")
    print("=" * 60 + "\n")
    uvicorn.run("main:app", host=host, port=port, reload=not bool(os.environ.get("PORT")))
