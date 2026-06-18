# 🗺️ Desi Fashion AI Studio — Repo Plan

This document outlines the target structure, conventions, and roadmap for the repository.

---

## Target Directory Layout

```
desi-fashion-ai-studio/
│
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   └── workflows/
│       └── ci.yml               # Lint + test on push/PR
│
├── src/                         # All Python backend code
│   ├── __init__.py
│   ├── main.py                  # Desktop app entry (CustomTkinter)
│   ├── api/
│   │   ├── __init__.py
│   │   ├── huggingface_clean.py # HuggingFace client
│   │   ├── gemini_generator.py  # Gemini / Imagen integration
│   │   ├── kolors_tryon.py      # Kolors VTON
│   │   ├── local_tryon.py       # Local GPU (optional)
│   │   ├── advanced_modifier.py # Modification pipeline
│   │   └── vton_api.py          # VTON abstraction
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── auth_manager.py      # Session management
│   │   └── database.py          # User persistence
│   ├── models/                  # Pydantic / dataclass models
│   │   └── __init__.py
│   ├── ui/                      # CustomTkinter panels
│   │   └── __init__.py
│   └── utils/                   # Shared helpers
│       └── __init__.py
│
├── frontend/                    # React + TypeScript (rename from 'Fashion Design App Homepage')
│   ├── src/
│   │   ├── App.tsx
│   │   ├── components/
│   │   │   ├── DesignStudio.tsx
│   │   │   ├── VirtualTryOn.tsx
│   │   │   └── Gallery.tsx
│   │   └── api/
│   │       └── client.ts        # Typed API client for Flask
│   ├── index.html
│   ├── package.json
│   └── vite.config.ts
│
├── api_server.py                # Flask REST bridge
│
├── assets/
│   ├── icons/
│   └── images/
│       └── banner.png           # README banner
│
├── docs/
│   ├── ARCHITECTURE.md          # System design deep-dive
│   ├── API_REFERENCE.md         # Flask endpoint docs
│   ├── GEMINI_SETUP.md          # Gemini billing guide
│   └── CONTRIBUTING.md          # Contributor guide
│
├── tests/
│   ├── test_api.py
│   ├── test_auth.py
│   ├── test_generation.py
│   └── test_tryon.py
│
├── scripts/                     # Utility scripts
│   ├── start.bat                # Windows quick start
│   ├── start.sh                 # Unix quick start
│   └── setup.bat
│
├── .env.example                 # Safe template — commit this ✅
├── .gitignore
├── README.md
├── REPO_PLAN.md                 # This file
├── requirements_clean.txt       # Minimal prod deps
├── requirements-dev.txt         # Dev + test deps
└── LICENSE
```

---

## 🚨 Security Audit (done)

| Item | Status | Action |
|---|---|---|
| Root `.env` excluded by `.gitignore` | ✅ | Already correct |
| `pr/.env` excluded | ✅ | Added `pr/venv/` coverage in new `.gitignore` |
| Hardcoded keys in Python source | ✅ Clean | All use `os.getenv()` + python-dotenv |
| `kolors.py` prints partial token to console | ⚠️ | Sanitize or delete `kolors.py` from root |
| `.env.example` added with placeholders | ✅ Done | Committed |
| GitHub secret scanning | 🔲 Enable | Repo Settings → Security → Secret scanning |

---

## 🧹 Cleanup Tasks

### Files to Remove / Consolidate
- [ ] `README_CLEAN.md`, `README_NEW.md` → merged into `README.md`
- [ ] Duplicate bat files: `START_ALL.bat`, `START_API.bat`, `START_COMPLETE.bat`, `TEST_LAUNCH.bat`, `RUN_DIAGNOSTICS.bat` → consolidate to `scripts/`
- [ ] `requirements.txt.backup` → delete
- [ ] Scattered markdown docs → consolidate into `docs/`
  - `AUTH_FEATURES_README.md`, `COLOR_METHODS_GUIDE.md`, `GEMINI_BILLING_REQUIRED.md`
  - `GEMINI_INTEGRATION.md`, `GEMINI_UPDATE_SUMMARY.md`, `INSTALLATION_GUIDE.md`
  - `INTEGRATION_README.md`, `MODIFICATION_DEBUG.md`, `QUICKSTART.md`, `TROUBLESHOOTING.md`
- [ ] `api_view.txt`, `implementation_plan.md` → move to `docs/` or delete
- [ ] `virtual-tryon.html`, `virtual_tryon.html` (duplicates) → keep one, move to `frontend/`
- [ ] `test_launch.html` → move to `tests/`
- [ ] `create_files.py`, `cleanup.py`, `update.py` → move to `scripts/`
- [ ] `kolors.py` at root (Replicate test script with token print) → sanitize or delete
- [ ] `pr/` subfolder → clarify purpose; the inner `venv/` is now gitignored
- [ ] Rename `Fashion Design App Homepage/` → `frontend/`
- [ ] Remove `src/api/huggingface.py` and `huggingface.py.backup` (superseded by `huggingface_clean.py`)

### Code Quality
- [ ] Add `pyproject.toml` with `ruff` for linting
- [ ] Add `pytest` with basic smoke tests in `tests/`
- [ ] Implement stub endpoints in `api_server.py` (currently all TODO)
- [ ] Type-hint all public functions
- [ ] Add `__all__` to `__init__.py` files

### CI/CD
- [ ] GitHub Actions: lint + test on PR (`.github/workflows/ci.yml`)
- [ ] Dependabot for Python + npm deps
- [ ] Optional: Docker Compose for one-command local setup

---

## 🌿 Branch Strategy

```
main        ← stable, always deployable
develop     ← integration branch
feature/*   ← new features
fix/*       ← bug fixes
docs/*      ← documentation only
```

---

## 🏁 Milestones

### v0.1 — Foundation *(current)*
- [x] Core generation pipeline (FLUX, SD, Gemini Imagen)
- [x] Virtual try-on (Kolors)
- [x] Auth system
- [x] Flask API bridge

### v0.2 — Polish
- [ ] Repo cleanup (all tasks above)
- [ ] CI pipeline
- [ ] Completed Flask endpoints
- [ ] Typed frontend API client

### v0.3 — Community
- [ ] Gallery with uploads
- [ ] User profiles
- [ ] Design sharing

### v1.0 — Production
- [ ] Docker deployment
- [ ] Rate limiting
- [ ] Error monitoring (Sentry)
