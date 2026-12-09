"""
AI Legal Advisor - Secure SQLite Database & Authentication Module
Uses Python's standard library (sqlite3, hashlib, secrets) with zero external dependencies.
Provides PBKDF2-HMAC-SHA256 password hashing, session token management, and relational storage.
"""

import os
import sqlite3
import hashlib
import secrets
import json
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List, Tuple

def _resolve_db_path() -> str:
    """Resolve a writable SQLite path across local, Render, and serverless Vercel environments."""
    env_path = os.environ.get("LEGAL_ADVISOR_DB_PATH")
    if env_path:
        return env_path
    if os.environ.get("VERCEL") or os.environ.get("AWS_LAMBDA_FUNCTION_NAME"):
        return "/tmp/legal_advisor.db"
    local_dir = os.path.dirname(os.path.abspath(__file__))
    if os.access(local_dir, os.W_OK):
        return os.path.join(local_dir, "legal_advisor.db")
    return "/tmp/legal_advisor.db"


DB_PATH = _resolve_db_path()
PBKDF2_ITERATIONS = 100_000


def get_db_connection() -> sqlite3.Connection:
    """Create a thread-safe connection with dict-like row access."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Initialize database tables, indexes, and default demo user."""
    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL COLLATE NOCASE,
            full_name TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            role TEXT DEFAULT 'Citizen / Individual',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_login TIMESTAMP
        )
    """)

    # 2. Sessions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            token TEXT PRIMARY KEY,
            user_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            expires_at TIMESTAMP NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    """)

    # 3. Saved Legal Cases table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS saved_cases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            simple_explanation TEXT,
            sources_json TEXT,
            confidence INTEGER DEFAULT 90,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    """)

    # 4. Drafted Legal Documents table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS drafted_documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            doc_type TEXT NOT NULL,
            title TEXT NOT NULL,
            recipient_name TEXT,
            full_text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    """)

    # 5. Audit logs table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            action TEXT NOT NULL,
            details TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 6. Research bookmarks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS research_bookmarks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            item_type TEXT NOT NULL,
            item_id TEXT NOT NULL,
            title TEXT NOT NULL,
            category TEXT,
            citation TEXT,
            snippet TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    """)

    # 7. Calculator runs history table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS calculator_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            calc_type TEXT NOT NULL,
            title TEXT NOT NULL,
            inputs_json TEXT,
            result_json TEXT,
            summary TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    """)

    conn.commit()

    # Seed demo user if no users exist
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        demo_salt = secrets.token_hex(16)
        demo_hash = _hash_password_with_salt("Password@123", demo_salt)
        cursor.execute("""
            INSERT INTO users (email, full_name, password_hash, salt, role)
            VALUES (?, ?, ?, ?, ?)
        """, (
            "demo@legaladvisor.ai",
            "Advocate Alex Morgan",
            demo_hash,
            demo_salt,
            "Legal Researcher & Citizen"
        ))
        demo_user_id = cursor.lastrowid

        # Seed sample saved cases for demo user
        sample_cases = [
            (
                demo_user_id,
                "Security Deposit Unlawful Withholding",
                "Property Law",
                "Can my landlord arbitrarily deduct 50,000 from my security deposit for normal wear and tear?",
                "Under Indian tenancy jurisprudence and the Transfer of Property Act 1882, security deposits are held in trust and cannot be deducted for ordinary wear and tear.",
                "Landlords cannot make arbitrary deductions. Send a formal statutory legal demand notice giving 15 days to refund.",
                json.dumps(["Transfer of Property Act 1882 Section 108", "Supreme Court guidelines on Security Deposits"])
            ),
            (
                demo_user_id,
                "Unpaid Salary & Experience Letter Withholding",
                "Employment & Labour Law",
                "Employer withheld 2 months salary after resignation despite completing 30 days notice.",
                "Withholding wages earned is unlawful under Payment of Wages Act 1936. Notice pay compliance mandates immediate Full and Final Settlement.",
                "Issue a formal legal demand notice citing Payment of Wages Act. If unpaid within 15 days, lodge a complaint with the Labour Commissioner.",
                json.dumps(["Payment of Wages Act 1936 Section 15", "Industrial Disputes Act 1947"])
            )
        ]
        cursor.executemany("""
            INSERT INTO saved_cases (user_id, title, category, question, answer, simple_explanation, sources_json)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, sample_cases)
        conn.commit()

    conn.close()


def _hash_password_with_salt(password: str, salt: str) -> str:
    """Cryptographically secure PBKDF2-HMAC-SHA256 password hash."""
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        PBKDF2_ITERATIONS
    ).hex()


def create_user(email: str, password: str, full_name: str, role: str = "Citizen / Individual") -> Dict[str, Any]:
    """Register a new user with PBKDF2 salt hashing."""
    email_clean = email.strip().lower()
    if not email_clean or "@" not in email_clean:
        raise ValueError("Please provide a valid email address.")
    if len(password) < 6:
        raise ValueError("Password must be at least 6 characters long.")
    if not full_name.strip():
        raise ValueError("Full name cannot be blank.")

    salt = secrets.token_hex(16)
    password_hash = _hash_password_with_salt(password, salt)

    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO users (email, full_name, password_hash, salt, role)
            VALUES (?, ?, ?, ?, ?)
        """, (email_clean, full_name.strip(), password_hash, salt, role.strip()))
        user_id = cursor.lastrowid
        conn.commit()

        # Log action
        cursor.execute("INSERT INTO audit_logs (user_id, action, details) VALUES (?, ?, ?)",
                       (user_id, "USER_SIGNUP", f"New account registered: {email_clean}"))
        conn.commit()

        return {
            "id": user_id,
            "email": email_clean,
            "full_name": full_name.strip(),
            "role": role.strip()
        }
    except sqlite3.IntegrityError:
        raise ValueError(f"An account with email '{email_clean}' already exists. Please sign in instead.")
    finally:
        conn.close()


def authenticate_user(email: str, password: str) -> Tuple[Dict[str, Any], str]:
    """Authenticate user credentials and create an active session token."""
    email_clean = email.strip().lower()
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, email, full_name, password_hash, salt, role
        FROM users WHERE email = ?
    """, (email_clean,))
    row = cursor.fetchone()

    if not row:
        conn.close()
        raise ValueError("Invalid email or password.")

    user_id = row["id"]
    stored_hash = row["password_hash"]
    salt = row["salt"]

    test_hash = _hash_password_with_salt(password, salt)
    if not secrets.compare_digest(stored_hash, test_hash):
        conn.close()
        raise ValueError("Invalid email or password.")

    # Create new session token (valid 14 days)
    session_token = secrets.token_urlsafe(32)
    expires_at = datetime.utcnow() + timedelta(days=14)

    cursor.execute("""
        INSERT INTO sessions (token, user_id, expires_at)
        VALUES (?, ?, ?)
    """, (session_token, user_id, expires_at.strftime("%Y-%m-%d %H:%M:%S")))

    # Update last login
    cursor.execute("UPDATE users SET last_login = CURRENT_TIMESTAMP WHERE id = ?", (user_id,))
    cursor.execute("INSERT INTO audit_logs (user_id, action, details) VALUES (?, ?, ?)",
                   (user_id, "USER_LOGIN", "Session started successfully"))
    conn.commit()

    user_data = {
        "id": row["id"],
        "email": row["email"],
        "full_name": row["full_name"],
        "role": row["role"]
    }
    conn.close()
    return user_data, session_token


def get_user_by_token(token: str) -> Optional[Dict[str, Any]]:
    """Retrieve user corresponding to a valid non-expired session token."""
    if not token:
        return None

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT u.id, u.email, u.full_name, u.role, u.created_at, s.expires_at
        FROM sessions s
        JOIN users u ON u.id = s.user_id
        WHERE s.token = ? AND datetime(s.expires_at) > datetime('now')
    """, (token,))
    row = cursor.fetchone()
    conn.close()

    if row:
        return {
            "id": row["id"],
            "email": row["email"],
            "full_name": row["full_name"],
            "role": row["role"],
            "created_at": str(row["created_at"])
        }
    return None


def invalidate_session(token: str) -> bool:
    """Log out user and remove session token."""
    if not token:
        return False
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM sessions WHERE token = ?", (token,))
    conn.commit()
    conn.close()
    return True


def change_password(user_id: int, current_pw: str, new_pw: str) -> bool:
    """Verify current password and update to new PBKDF2 hash."""
    if len(new_pw) < 6:
        raise ValueError("New password must be at least 6 characters.")

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password_hash, salt FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        raise ValueError("User not found.")

    old_hash = _hash_password_with_salt(current_pw, row["salt"])
    if not secrets.compare_digest(old_hash, row["password_hash"]):
        conn.close()
        raise ValueError("Current password is incorrect.")

    new_salt = secrets.token_hex(16)
    new_hash = _hash_password_with_salt(new_pw, new_salt)

    cursor.execute("UPDATE users SET password_hash = ?, salt = ? WHERE id = ?", (new_hash, new_salt, user_id))
    cursor.execute("INSERT INTO audit_logs (user_id, action, details) VALUES (?, ?, ?)",
                   (user_id, "PASSWORD_CHANGED", "Password updated successfully"))
    conn.commit()
    conn.close()
    return True


# -------------------------------------------------------------
# Case Management & Document Storage
# -------------------------------------------------------------

def save_user_case(user_id: int, title: str, category: str, question: str,
                   answer: str, simple_explanation: str = "", sources: List[str] = None,
                   confidence: int = 90) -> Dict[str, Any]:
    """Save an analyzed legal case to the user's permanent dossier."""
    conn = get_db_connection()
    cursor = conn.cursor()

    sources_json = json.dumps(sources or [])
    cursor.execute("""
        INSERT INTO saved_cases (user_id, title, category, question, answer, simple_explanation, sources_json, confidence)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (user_id, title.strip(), category.strip(), question.strip(), answer.strip(), simple_explanation.strip(), sources_json, confidence))
    case_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return {
        "id": case_id,
        "title": title,
        "category": category,
        "created_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    }


def get_user_cases(user_id: int) -> List[Dict[str, Any]]:
    """Retrieve all saved cases for a user ordered by newest first."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, title, category, question, answer, simple_explanation, sources_json, confidence, created_at
        FROM saved_cases
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()

    cases = []
    for r in rows:
        try:
            sources = json.loads(r["sources_json"]) if r["sources_json"] else []
        except Exception:
            sources = []
        cases.append({
            "id": r["id"],
            "title": r["title"],
            "category": r["category"],
            "question": r["question"],
            "answer": r["answer"],
            "simple_explanation": r["simple_explanation"],
            "sources": sources,
            "confidence": r["confidence"],
            "created_at": str(r["created_at"])
        })
    return cases


def delete_user_case(user_id: int, case_id: int) -> bool:
    """Delete a saved case belonging to user."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM saved_cases WHERE id = ? AND user_id = ?", (case_id, user_id))
    affected = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return affected


def save_user_draft(user_id: int, doc_type: str, title: str, recipient_name: str, full_text: str) -> Dict[str, Any]:
    """Save a drafted legal notice or application."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO drafted_documents (user_id, doc_type, title, recipient_name, full_text)
        VALUES (?, ?, ?, ?, ?)
    """, (user_id, doc_type.strip(), title.strip(), recipient_name.strip(), full_text.strip()))
    draft_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return {
        "id": draft_id,
        "doc_type": doc_type,
        "title": title,
        "created_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    }


def get_user_drafts(user_id: int) -> List[Dict[str, Any]]:
    """List all saved drafts for a user."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, doc_type, title, recipient_name, full_text, created_at
        FROM drafted_documents
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()

    return [{
        "id": r["id"],
        "doc_type": r["doc_type"],
        "title": r["title"],
        "recipient_name": r["recipient_name"],
        "full_text": r["full_text"],
        "created_at": str(r["created_at"])
    } for r in rows]


def delete_user_draft(user_id: int, draft_id: int) -> bool:
    """Delete a saved draft."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM drafted_documents WHERE id = ? AND user_id = ?", (draft_id, user_id))
    affected = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return affected


# -------------------------------------------------------------
# Research Bookmarks & Saved Precedents
# -------------------------------------------------------------

def save_user_bookmark(
    user_id: int,
    item_type: str,
    item_id: str,
    title: str,
    category: str = "",
    citation: str = "",
    snippet: str = ""
) -> Dict[str, Any]:
    """Bookmark a case precedent, statute, or knowledge base entry."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO research_bookmarks (user_id, item_type, item_id, title, category, citation, snippet)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (user_id, item_type.strip(), item_id.strip(), title.strip(), category.strip(), citation.strip(), snippet.strip()))
    b_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return {
        "id": b_id,
        "user_id": user_id,
        "item_type": item_type,
        "item_id": item_id,
        "title": title,
        "category": category,
        "citation": citation,
        "snippet": snippet,
        "created_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    }


def get_user_bookmarks(user_id: int) -> List[Dict[str, Any]]:
    """Retrieve all research bookmarks saved by the user."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, item_type, item_id, title, category, citation, snippet, created_at
        FROM research_bookmarks
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()

    return [{
        "id": r["id"],
        "item_type": r["item_type"],
        "item_id": r["item_id"],
        "title": r["title"],
        "category": r["category"],
        "citation": r["citation"],
        "snippet": r["snippet"],
        "created_at": str(r["created_at"])
    } for r in rows]


def delete_user_bookmark(user_id: int, bookmark_id: int) -> bool:
    """Remove a bookmark."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM research_bookmarks WHERE id = ? AND user_id = ?", (bookmark_id, user_id))
    affected = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return affected


# -------------------------------------------------------------
# Legal Calculator History
# -------------------------------------------------------------

def save_calculator_result(
    user_id: int,
    calc_type: str,
    title: str,
    inputs: Dict[str, Any],
    result: Dict[str, Any],
    summary: str
) -> Dict[str, Any]:
    """Store calculated outcome (Gratuity, Cheque bounce timeline, MACT compensation)."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO calculator_history (user_id, calc_type, title, inputs_json, result_json, summary)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, calc_type.strip(), title.strip(), json.dumps(inputs), json.dumps(result), summary.strip()))
    calc_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return {
        "id": calc_id,
        "calc_type": calc_type,
        "title": title,
        "summary": summary,
        "created_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    }


def get_user_calculations(user_id: int) -> List[Dict[str, Any]]:
    """Fetch saved calculations for the user."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, calc_type, title, inputs_json, result_json, summary, created_at
        FROM calculator_history
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()

    out = []
    for r in rows:
        try:
            inputs = json.loads(r["inputs_json"]) if r["inputs_json"] else {}
        except Exception:
            inputs = {}
        try:
            res = json.loads(r["result_json"]) if r["result_json"] else {}
        except Exception:
            res = {}
        out.append({
            "id": r["id"],
            "calc_type": r["calc_type"],
            "title": r["title"],
            "inputs": inputs,
            "result": res,
            "summary": r["summary"],
            "created_at": str(r["created_at"])
        })
    return out


def delete_user_calculation(user_id: int, calc_id: int) -> bool:
    """Delete a saved calculation."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM calculator_history WHERE id = ? AND user_id = ?", (calc_id, user_id))
    affected = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return affected


def get_user_audit_logs(user_id: int, limit: int = 20) -> List[Dict[str, Any]]:
    """Retrieve recent user audit activities."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, action, details, created_at
        FROM audit_logs
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT ?
    """, (user_id, limit))
    rows = cursor.fetchall()
    conn.close()

    return [{
        "id": r["id"],
        "action": r["action"],
        "details": r["details"],
        "created_at": str(r["created_at"])
    } for r in rows]


# Auto-initialize database schema when module is loaded
init_db()

