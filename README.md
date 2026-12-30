# CareerBridge AI – Intelligent Internship Finder & Scholarship Recommender

*Your Intelligent Gateway to Internships and Scholarships.*

## 1. Introduction
CareerBridge AI is a Python/Streamlit application that helps university students find internships and
scholarships that fit their profile. Two engines run inside one app: an **Internship Finder** and a
**Scholarship Recommender**.

## 2. Problem statement
1. Students struggle to find internships that match their skills and interests.
2. Students struggle to find scholarships they are actually eligible for.

## 3. Objectives
- Store a private student profile (SQLite).
- Rank internships and scholarships with TF-IDF, cosine similarity and weighted scoring.
- Check mandatory scholarship rules **separately** from ranking.
- Explain every recommendation (matched skills, missing skills, missing information).
- Never invent opportunities, deadlines, funding or URLs. Missing data shows as "Not specified".

## 4. Main features
Student profile · internship search + filters · scholarship recommender with 4 eligibility statuses ·
explanations · PDF resume analyzer · saved opportunities · application tracker · Plotly analytics ·
data collection architecture (CSV/JSON import, optional public API) · 50+ unit tests.

## 5. Technologies
Python 3, Streamlit, Pandas, NumPy, scikit-learn, SQLite, Plotly, pypdf, requests, BeautifulSoup,
python-dotenv, pytest.

## 6. AI recommendation methodology
1. **TF-IDF** turns text (skills, interests, descriptions) into number vectors.
2. **Cosine similarity** measures how close two vectors are (0 = different, 1 = identical).
3. **Rule-based matching** compares skills, degree, location, CGPA, nationality, etc.
4. **Weighted scoring** combines the parts (weights live in `config/settings.py`):

| Internship | Weight | Scholarship | Weight |
|---|---|---|---|
| Skills | 40% | Degree level | 20% |
| Interests | 20% | Academic (CGPA) | 25% |
| Degree relevance | 15% | Field of study | 20% |
| Location/work mode | 15% | Nationality | 15% |
| Experience | 10% | Country preference | 10% |
| | | Other eligibility | 10% |

These are recommendation weights, **not** official selection criteria.
5. **Eligibility** (`modules/eligibility_checker.py`) runs on its own. Statuses: *Eligible based on available
information*, *Potentially eligible – verification required*, *Not eligible – mandatory requirement not met*,
*Insufficient information*. A failed mandatory rule always pushes a scholarship below the others, whatever its score.

## 7. Database design
SQLite file `data/careerbridge.db`, created automatically. Tables: `students`, `internships`, `scholarships`,
`saved_opportunities`, `applications`, `resume_analysis`, `data_sources`. Private tables use `student_id`
foreign keys and every private query filters by it. All SQL is parameterized. See `database/schema.sql`.

## 8. Folder structure
```
CareerBridge_AI/
├── app.py                      Home page (login by email)
├── requirements.txt  README.md  .env.example  .gitignore  pytest.ini
├── config/settings.py          paths, weights, constants
├── database/schema.sql  db.py  tables + DatabaseManager
├── data/                       demo CSVs (DEMO DATA) and the SQLite file
├── modules/                    core logic (models, engine, eligibility, finder, recommender,
│                               data_collector, resume_analyzer, application_tracker, analytics, student_profile)
├── services/                   database <-> module glue + source_adapters.py
├── pages/                      Streamlit pages (sidebar navigation is automatic)
├── utils/                      validators, helpers, formatting, ui (Streamlit helpers)
├── tests/                      pytest tests (no internet needed)
└── docs/                       PROJECT_EXPLANATION.md, SYSTEM_ARCHITECTURE.md, VIVA_QUESTIONS.md
```

## 9. Data sources
- **Demo data** (`data/*_demo.csv`): fictional records, always labelled **DEMO DATA**, no application URLs.
- **Your own verified datasets**: import CSV/JSON on the *About* page (source name and URL are saved with each record).
- **Optional public API**: Remotive remote jobs (`ENABLE_REMOTIVE_API=true` in `.env`); only titles containing
  "intern" are kept. Check Remotive's current terms before using it.
- **Optional JSON feed**: any feed you are permitted to read (`CUSTOM_JSON_FEED_URL`); `robots.txt` is checked first.
- **Official homepages** (HEC, Fulbright/USEFP, DAAD, Erasmus+, Commonwealth, Chevening) are listed in the app for
  manual checking. **LinkedIn, Indeed and Internshala are link-out only** – this project does not scrape them.
- **National Internship Program (Pakistan):** I could not confirm one current official government portal, so no URL is
  hard-coded. Find the official page yourself and add verified listings via CSV/JSON.

Rules followed: no CAPTCHA/paywall/authentication bypass, original URL and retrieval date saved, expired items flagged,
clear message when a source is unavailable.

## 10. Installation (Windows)
```
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 11. VS Code setup
1. Install Python and VS Code, then add the *Python* extension.
2. File → Open Folder → `CareerBridge_AI`.
3. `Ctrl+Shift+P` → *Python: Select Interpreter* → choose the `venv` one.
4. Open a terminal (`Ctrl+``) – it should show `(venv)`.

## 12. Run
```
streamlit run app.py
```
Your browser opens at `http://localhost:8501`. The database and demo data load automatically.

## 13. How to use
1. **Student Profile** → fill the form (add nationality and CGPA for scholarship checks) → Save.
2. **Dashboard** → see matches, deadlines and charts.
3. **Internship Finder** / **Scholarship Recommender** → read explanations, press *Save*.
4. **Resume Analyzer** → upload a PDF to compare with an internship.
5. **Saved Opportunities** → *Mark as applied*; **Application Tracker** → update status and notes.
Next time, enter your email on the Home page to load your profile (no password – see Limitations).

## 14. Testing
```
pytest -v
```
Tests use sample data only (no internet).

## 15. Limitations
- No password login; this is a local single-user tool. Add authentication before any public deployment.
- Demo records are fictional. Real data must be imported or fetched from permitted sources.
- Resume analysis is keyword based; scanned PDFs without text are not supported (no OCR).
- Experience level is estimated from the semester number.
- TF-IDF ignores meaning (synonyms are handled only by a small alias table).
- The Streamlit pages were written against the Streamlit API but could not be launched in the build sandbox
  (no internet to install Streamlit), so run the app once and report any error you see.

## 16. Future improvements
Authentication with hashed passwords, sentence-embedding similarity, more official adapters, email deadline
reminders, OCR for scanned resumes, admin tools for verifying records.

## 17. References
scikit-learn TF-IDF and cosine-similarity docs · Streamlit docs · SQLite docs · pypdf docs · Plotly docs.
