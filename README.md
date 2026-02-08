# 💸 MoneyLenz

**MoneyLenz** is a personal expense analytics and visualization web application that helps users see where their money goes through clean dashboards and insightful metrics.

## 🚀 Vision

MoneyLenz is not just an expense tracker. It is a:
- 📊 Data visualization dashboard
- 🧠 Analytics-first finance app
- 🧪 Learning project for SQL, backend, and data analysis
- 🧱 Scalable foundation for future ML features

## ✨ Features

### ✅ Current
- Static HTML + CSS dashboard
- Mock data support (no database yet)
- KPI-ready architecture

### 🔜 Planned
- Expense entry form logic
- KPI cards (expense, income, savings, avg daily spend)
- Interactive charts (monthly, category-wise, daily)
- Budget vs actual analysis
- SQLite database integration

## 🧱 Tech Stack

| Layer | Technology |
|------|------------|
| Frontend | HTML, CSS, JavaScript |
| Backend | Static HTML |
| Data (later) | SQLite, SQL |
| Analytics | Pandas |
| Visualization | Chart.js |

## 📁 Project Structure

```
MoneyLenz/
├── index.html
├── style.css
└── README.md
```

## ▶️ Run Locally

```bash
python -m http.server 8000
```

Open `http://127.0.0.1:8000/` in your browser.

## 🚢 Deploy (GitHub Pages)

1. Commit and push this repo to GitHub.
2. In GitHub, go to **Settings → Pages**.
3. Set **Source** to your default branch and **/ (root)** folder.
4. Save. Your site will be available at the Pages URL GitHub shows you.

### Troubleshooting GitHub Pages

- **"Page not found" or old Flask files still show up:** make sure your repo root only has `index.html`, `style.css`, and `README.md`. If you still see Flask files in GitHub, remove them locally and push:

```bash
git rm -r app.py templates static wsgi.py requirements.txt Procfile Dockerfile
git commit -m "Remove Flask server files for static Pages site"
git push
```

- **Custom domain error:** if you don’t own a real domain (like `example.com`), leave the custom domain field empty in **Settings → Pages**. GitHub Pages requires a full domain name.

### ✅ Fresh repo (cleanest option)

If you want to avoid confusion, create a brand‑new repo that only contains the static files:

```bash
git init
git add index.html style.css README.md .nojekyll
git commit -m "Initial static MoneyLenz site"
git branch -M main
git remote add origin https://github.com/<your-username>/<new-repo>.git
git push -u origin main
```

Then enable **Settings → Pages** for that new repo (Branch: `main`, Folder: `/ (root)`).

## 🧠 Learning Philosophy

This project is built alongside a 21-day SQL challenge and focuses on:
- Understanding data before storing it
- Building analytics before persistence
- Learning SQL in a real-world context

## 📜 License

This project is for learning and personal use.
