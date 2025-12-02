# API Testing Mini Project (Python + PyTest + Requests)

A tiny, ready-to-run API testing project that exercises a public API (`https://reqres.in`) using
**pytest**, **requests**, and **pytest-html**. Perfect for interviews and quick demos.

---

## 🔧 Tech Stack
- Python 3.8+
- `pytest` for test execution
- `requests` for HTTP calls
- `pytest-html` for pretty HTML reports

---

## 📁 Project Structure
```
api-testing-mini/
├─ requirements.txt
├─ conftest.py
├─ tests/
│  └─ test_users_api.py
└─ .gitignore
```

---

## ✅ What the Tests Cover
- GET list users (with pagination)
- GET single user (success + 404 not found)
- POST create user
- PUT full update
- PATCH partial update
- DELETE user (204 no content)

Each test includes **clear, line-by-line comments** explaining what’s happening and why.

---

## 🖥 Run in PyCharm (Step-by-step)

1. **Open Project**
   - `File → Open…` and select the `api-testing-mini` folder.

2. **Create Virtual Environment**
   - If prompted, let PyCharm create a new venv for you (recommended).
   - Or open the Terminal in PyCharm and run:
     ```bash
     python -m venv .venv
     # Linux/Mac:
     source .venv/bin/activate
     # Windows PowerShell:
     # .venv\Scripts\Activate.ps1
     ```

3. **Install Dependencies**
   - In PyCharm Terminal:
     ```bash
     pip install -r requirements.txt
     ```

4. **Run Tests**
   - From Terminal (concise):
     ```bash
     pytest -q
     ```
   - With HTML report:
     ```bash
     pytest --html=report.html --self-contained-html
     ```
   - Open `report.html` in your browser to view the results.

> Tip: You can also right-click the `tests` folder in PyCharm and select **Run 'pytest in tests'**.

---

## ☁️ Upload to GitHub (Quick Guide)

1. **Initialize Git (inside `api-testing-mini`)**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: API testing mini project"
   ```

2. **Create a New Repo on GitHub**
   - Go to GitHub → New repository → name it `api-testing-mini` (or any name).

3. **Connect Local → GitHub**
   ```bash
   git branch -M main
   git remote add origin https://github.com/<your-username>/<your-repo>.git
   git push -u origin main
   ```

---

## 🗣 Talk Track for Interviews
- API-first strategy; fast feedback before UI exists.
- Coverage across positive/negative paths and HTTP verbs.
- Stable, fast tests integrated into CI (GitHub Actions/Jenkins).
- HTML evidence report for managers/stakeholders.

---

## ❓ Troubleshooting
- If network blocks external calls, run on a different network or via mobile hotspot.
- If `pytest` not found, ensure your **virtual environment** is activated.
- On corporate proxies, set `HTTP_PROXY/HTTPS_PROXY` environment variables before running.

---

Happy testing! 🎯
