# SDE Intern Demo (Python)

Simple Flask-based demo project suitable for an SDE intern portfolio. It implements a tiny backend API and a minimal frontend to demonstrate full-stack development, recommender logic, and clean code practices.

Getting started (Windows):

1. Create and activate a virtual environment

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

3. Run the app

```powershell
python "sde_intern_project/app.py"
```

Open http://localhost:5000 in a browser. Select one or more items and click "Get Recommendations".

What this demonstrates:
- REST API with Flask
- Simple content-based recommendation (cosine similarity)
- Minimal frontend calling the API
- Easy extension points: add auth, DB, tests, CI/CD
