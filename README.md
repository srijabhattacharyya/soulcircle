# SoulCircle 🌙
### AI-Powered Mental Wellness Companion

A gentle space for reflection, mood tracking, and emotional support — built with Python, Streamlit, and Google Gemini AI.

---

## Features
- 💬 **AI Wellness Chat** — Empathetic AI companion (Luna) for emotional support
- 📔 **Daily Journal** — Guided journaling with mood tagging
- 🎯 **Mood Tracker** — Log and visualize your emotional patterns
- 🌿 **Coping Toolkit** — Evidence-based grounding and breathing techniques

---

## Deploy in 5 minutes (Streamlit Cloud)

### Step 1 — Push to GitHub
```bash
git init
git add .
git commit -m "SoulCircle initial commit"
# Create a new repo on github.com, then:
git remote add origin https://github.com/YOUR_USERNAME/soulcircle.git
git push -u origin main
```

### Step 2 — Deploy on Streamlit Cloud
1. Go to **share.streamlit.io**
2. Sign in with GitHub
3. Click **"New app"**
4. Select your repo → branch: `main` → file: `app.py`
5. Click **Deploy**

### Step 3 — Add your API key (no code needed!)
1. In Streamlit Cloud, go to your app → **Settings** → **Secrets**
2. Add: `GEMINI_API_KEY = "your_key_here"`
3. Or just paste the key in the sidebar when using the app

---

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## Tech Stack
- **Frontend:** Streamlit
- **AI:** Google Gemini 1.5 Flash (free tier)
- **Language:** Python 3.10+

---

## Project Context
Built as part of a mental wellness initiative for an NGO focused on student wellbeing.

*SoulCircle is not a substitute for professional mental health support.*
