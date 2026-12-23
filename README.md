# python-backend-ai

> A structured, test-driven engineering progression from **Python 3.12 fundamentals, OOP & HTTP** to **production FastAPI backends, PostgreSQL databases, Zero-Trust Security, and Applied AI Systems (RAG, Evals & MCP)** — built in public, one commit per session.

**Author:** [Sujoy Behera](https://github.com/SujoyBehera) · B.Tech CSE @ SRMIST KTR (Class of 2029)

---

## Architecture & Learning Philosophy

This repository follows a **2-Tier Project-Reinforced Architecture (v2.3)**:
1. **Practice Mini-Clones & Skill Drills (Every Module):** Focused multi-file builds inside this monorepo to cement core backend concepts, idempotency guards, and automated assertions.
2. **Real-User Flagship System (Phases 2 → 4):** One production-grade non-clone application deployed live with `AGENTS.md`, `SECURITY.md`, `EVALS.md` (20+5 golden eval set), and a 4-question engineering `CASE_STUDY.md`.

---

## Tech Stack

| Layer | Technologies | Status |
| :--- | :--- | :--- |
| **Language & Core** | Python 3.12, Type Hints, OOP, `@dataclass`, Custom Exceptions, JSON I/O | ✅ Active |
| **HTTP & Web Clients** | `requests` (Query Params, Headers, Status Codes, Timeouts), `BeautifulSoup4`, `.env` | ✅ Active (Module 1.3) |
| **Testing & Tooling** | `pytest`, `assert`-driven verification, `.venv`, Git Branching & Rebase | ✅ Active |
| **Backend Framework** | FastAPI, Pydantic v2, REST CRUD, `Depends()`, `async/await`, `TestClient` | ⏳ Phase 2 |
| **Database & Security** | PostgreSQL (`EXPLAIN ANALYZE`), SQLAlchemy 2.0, Alembic, Argon2 (`pwdlib`), JWT, BOLA Defense | ⏳ Phase 3 |
| **DevOps & Cloud** | Docker, `docker-compose`, Redis, GitHub Actions CI, Cloud Deployment | ⏳ Phase 3 |
| **Applied AI & MCP** | Google Gemini SDK (`google-genai`), Cost Routing, `pgvector` RAG, 20+5 Evals, Safe MCP Server | ⏳ Phase 4 |

---

## Repository Structure

```text
python-backend-ai/
├── dailypractice/                         # Daily hands-on modules & assertion checks
│   ├── day6_check.py                      # Virtual environment (.venv) & sys.prefix verification
│   ├── helpers.py                         # Typed string/tag cleaning utilities & safe mutable defaults
│   ├── day8_main.py                       # Module imports & mutable default argument tests
│   ├── models.py                          # OOP APIKey class with rate-limiting state & methods
│   ├── day9_main.py                       # Instance isolation & rate-limit assertion suite
│   ├── day10_models.py                    # @dataclass (ServerConfig) & class inheritance (Developer)
│   ├── day10_main.py                      # Dataclass equality & method overriding assertions
│   ├── day11_http_lab.py                  # Live GitHub REST API client (200/401/404, query params, headers)
│   └── day12_api_client.py                # Crash-proof API client (timeouts, raise_for_status, exception hierarchy)
│
├── micro_project_01_expense_tracker_cli/  # Skill Drill 1: Personal Expense Tracker CLI (Complete)
│   ├── expense_models.py                  # Custom InvalidExpenseError & @dataclass Expense model
│   ├── tracker.py                         # ExpenseTracker engine with validation & JSON file persistence
│   └── main.py                            # Automated persistence/edge-case test suite & interactive CLI
│
├── requirements.txt                       # Pinned dependencies (requests, pytest)
├── .gitignore                             # Excludes .venv/, __pycache__/, .env secrets & local state
└── README.md
```

---

## Progression Log

### Phase 1: Python Foundations, Local Dev Tooling & HTTP
- [x] **Module 1.1 — Core Python, Debugging & JSON I/O (Days 1–5):**
  - Lists, list comprehensions, safe `.get()` lookups, frequency counters, string normalization, `set` deduplication ($O(1)$ lookups), mutability & `.copy()`, traceback debugging, `try/except`, `assert`, and JSON file I/O.
- [x] **Module 1.2 — Local Environment, Git, Type Hints & OOP (Days 6–10.1):**
  - Local Python 3.12 & `.venv`, Git branching/rebasing, type hints, multi-file modules (`if __name__ == "__main__"`), OOP classes (`__init__`, `self`), inheritance (`super()`), `@dataclass`, and idempotency guards.
  - **Skill Drill 1 Completed:** *Personal Finance & Expense Tracker CLI* (`micro_project_01_expense_tracker_cli/`)
- [ ] **Module 1.3 — HTTP, Resilient APIs, Web Scraping & `pytest` (Days 11–16 — In Progress):**
  - [x] **Day 11:** HTTP request/response anatomy, methods, headers, query params, status codes (`200`, `401`, `403`, `404`, `429`, `500`), and live GitHub API inspection with `requests`.
  - [x] **Day 12:** Crash-proof external REST API client (`timeout`, `raise_for_status()`, `Timeout` / `HTTPError` / `RequestException` handling).
  - [ ] **Days 13–16:** Exponential backoff retries & pagination, Multi-Page Web Scraper (`BeautifulSoup4`), `.env` secrets, `pytest` idempotency tests, and Milestone 1 CLI Data Pipeline.

---

## Run Locally

```powershell
# 1. Clone the repository
git clone https://github.com/SujoyBehera/python-backend-ai.git
cd python-backend-ai

# 2. Create and activate the virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Install pinned dependencies
pip install -r requirements.txt

# 4. Run verification scripts & Skill Drill 1
python dailypractice/day11_http_lab.py
python dailypractice/day12_api_client.py
python micro_project_01_expense_tracker_cli/main.py
```

---

## Commit Convention

`feat:` new feature/module · `fix:` bug fix · `test:` assertions/unit tests · `docs:` documentation · `refactor:` folder/code restructuring

---

*Built with consistency: learn → build → test → commit.*
