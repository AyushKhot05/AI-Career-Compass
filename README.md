# AI Career Compass

**An intelligent, multi-dimensional decision-support platform designed to help students discover compatible career paths, identify skill gaps, and follow personalized learning roadmaps.**

---
## Table of Contents
1. [Project Highlights](#project-highlights)
2. [Overview](#overview)
3. [Features](#features)
4. [Project Workflow](#project-workflow)
5. [Screenshots](#screenshots)
6. [Technology Stack](#technology-stack)
7. [Project Architecture](#project-architecture)
8. [Recommendation Methodology](#recommendation-methodology)
9. [Future Enhancements](#future-enhancements)
10. [Acknowledgements](#acknowledgements)
11. [License](#license)

---
## Project Highlights
* **Modular Flask Architecture**: Built using the Application Factory pattern with clean, isolated Blueprints for Authentication, Assessment, Results, Dashboard, and Admin modules.
* **Deterministic Vector Scoring Engine**: Employs mathematical profile comparison logic based on interest, skills, work styles, and goals rather than fragile hardcoded if/else rules.
* **Comprehensive 5-Stage Assessment**: Uses structured Likert scale ratings, proficiency metrics, and academic profiles modeled after industrial counseling tools (e.g. O*NET).
* **Automated Skill Gap Analysis**: Maps student capabilities against career requirements to compute priority ranks, estimate weeks needed to close gaps, and recommend resources.
* **Multi-Horizon Learning Roadmaps**: Automatically compiles actionable milestone roadmaps spanning 6 months, 1 year, 2 years, and 4 years based on the student's unique profile.
* **Interactive Client-Side Visualizations**: Integrates dynamic Chart.js radar charts and horizontal bar charts for profile visualization and skill snapshots.
* **Admin Analytics Control Board**: Features global platform stats, assessment completion rates, and trending career matches for administrator oversight.
---
## Overview
### The Problem
Traditional career guidance applications typically rely on simple quizzes with arbitrary multiple-choice questions. These simple tools often recommend careers based on basic rule match-ups, which fails to reflect the complexity of real-world career planning. Additionally, students are left without actionable guidance on how to actually enter their recommended field or bridge their current skill deficiencies.
### The Solution
**AI Career Compass** is a professional decision-support system that treats career planning as a multi-dimensional matching problem. The system evaluates a student across academic background, core domain interests, behavioral work styles, current technical proficiencies, and long-term career goals. Instead of telling the student what they "should" become, it calculates numerical compatibility scores across 25+ detailed career paths, exposes skill gaps, and details structured learning paths to help them achieve their goals.

---
## Features
### 🔒 User Authentication
* Session-based user sign-in and registration.
* Secure password hashing using PBKDF2 with SHA256.
* Built-in rate limiting (`Flask-Limiter`) protecting authentication endpoints against brute-force attacks.
* Auto-promotion of the first registered user to **Administrator** for ease of review.
### 📋 Student Profile Management
* Capture academic level, study field, GPA, completed projects, and existing certifications.
* Automated profile storage and mapping to the SQLite backend database.
### 🧭 Multi-Stage Career Assessment
A unified 5-step self-report assessment covering:
1. **Academic Profile**: Formal education and project highlights.
2. **Career Interests**: Rating interest across 9 domains (Technology, Design, Science, Finance, Business, etc.).
3. **Work Style**: Behavioral assessment containing 15 Likert-scale statements.
4. **Skill Self-Assessment**: Skill rating (0-3: None to Advanced) across 18 target areas.
5. **Career Goals**: Salary requirements, work settings, timeline, and industry preferences.
### 🧮 Career Recommendation Engine
* Mathematical compatibility scoring based on user inputs.
* Calculates weights across 12 dimensions to return the top 5 matching careers.
* Provides confidence ratings (High/Medium/Low) based on assessment completion depth.
### 🎯 Skill Gap Analysis
* Detailed side-by-side comparison of user skill levels against target career benchmarks.
* Prioritizes gaps (High/Medium/Low) and estimates time to completion (e.g., 8–12 weeks).
* Curates learning resources including books, courses, and platform recommendations.
### 🗺️ Personalized Learning Roadmap
* Automatically builds a multi-horizon milestone plan (6 Months, 1 Year, 2 Years, 4 Years).
* Maps specific goals (e.g., higher studies, startups) directly into timeline milestones.
* Tracks milestones such as portfolio projects, certifications, and networking targets.
### 🏠 Dashboard & Progress Tracking
* Unified dashboard showing assessment history and saved career paths.
* Interactive dashboard displaying assessment history, compatibility scores, skill visualizations, and saved careers.
* Progress tracking for incomplete assessments with resuming capability.
### 🔍 Career Explorer
* Directory of all 25+ seeded career profiles.
* Filter careers by industry category and search by title.
* Bookmarking functionality to save careers for future reference.
### 📊 Charts & Visualizations
* Interactive radar charts representing interest domains and skills.
* Horizontal bar charts presenting technical capability levels.
### 📄 PDF Report Export
* Generate printable PDF reports summarizing career recommendations, compatibility analysis, and learning roadmaps.
### 🤖 AI-Assisted Career Guidance
* Optional Gemini API integration to write personalized match descriptions and contextual insights.
* Full local fallback capability that operates seamlessly when API keys are not configured or rate limits are reached.
---
## Project Workflow
```
Register
  ↓
Login
  ↓
Student Profile (Stage 1)
  ↓
Interest Assessment (Stage 2)
  ↓
Work Style Assessment (Stage 3)
  ↓
Skill Self-Assessment (Stage 4)
  ↓
Career Goals (Stage 5)
  ↓
Scoring Engine Compatibility Analysis
  ↓
Ranked Career Recommendations
  ↓
Skill Gap & Learning Roadmap Generation
  ↓
Student Dashboard & Explore Module
  ↓
Print / Export PDF Report
```
---
## Screenshots

### 🔐 Authentication

![Login](screenshots/authentication.png)

Secure authentication interface with a modern, responsive design for user registration and login.

---

### 📊 Dashboard

![Dashboard](screenshots/dashboard.png)

Personalized dashboard displaying assessment history, career recommendations, saved careers, and overall progress.

---

### 🔍 Explore Careers

![Explore Careers](screenshots/careers.png)

Browse and search across 25+ career paths with category filters, salary insights, growth outlook, and required skill summaries.

---

### 🎯 Career Recommendation

![Career Recommendation](screenshots/recommendation.png)

Detailed career recommendation page showing compatibility score, AI-generated insights, salary information, strengths, and overall career suitability.

---

### 📈 Skill Gap Analysis

![Skill Gap Analysis](screenshots/skill-gap-analysis.png)

Analyze the difference between current skills and career requirements with prioritized improvement areas, recommended certifications, and essential technologies.

---

### 🗺️ Personalized Learning Roadmap

![Learning Roadmap](screenshots/learning-roadmap.png)

Dynamic learning roadmap outlining milestones, projects, certifications, and learning objectives across multiple time horizons to help students prepare for their chosen career.

---
## Technology Stack

| Category | Technologies |
|-----------|-------------|
| Backend | Flask, Python |
| Frontend | HTML5, CSS3, JavaScript |
| Database | SQLite |
| Charts | Chart.js |
| AI Integration | Google Gemini API (Optional) |
| Authentication | Werkzeug Password Hashing |
| Security | Flask-Limiter |
| PDF Export | Browser Print Support |

---
---
## Project Architecture
The project is structured according to modular software engineering patterns:
```
AI-Career-Compass/
├── run.py                    # Entry point
├── config.py                 # Environment configurations
├── requirements.txt          # Python dependencies
├── app/                      # Application Package
│   ├── __init__.py           # Application Factory setup
│   ├── extensions.py         # Shared extension instances
│   ├── database/             # SQLite schema and seeds
│   │   ├── schema.py         # Table creation statements
│   │   └── seed_careers.py   # Seeding data for 25 careers
│   ├── auth/                 # Sign-in/Sign-up Blueprint
│   ├── assessment/           # Multi-stage assessment flow
│   ├── engine/               # scoring, gap analysis, and roadmap logic
│   ├── results/              # Match reports and details
│   ├── dashboard/            # Student profiles and explorer
│   ├── admin/                # Administrator analytics
│   ├── ai/                   # AI narrative generator
│   └── utils/                # Database connection and decorator helpers
├── templates/                # Jinja2 HTML templates
└── static/                   # CSS stylesheets and vanilla JavaScript assets
```
---
## Recommendation Methodology

The recommendation engine uses a **deterministic compatibility scoring algorithm** rather than AI to identify the most suitable career paths.

Each career is evaluated using weighted criteria:

| Evaluation Factor | Weight |
|-------------------|:------:|
| Interest Alignment | 25% |
| Skill Readiness | 25% |
| Work Style Match | 20% |
| Goal Alignment | 15% |
| Academic & Profile Strength | 15% |

The final compatibility score is calculated by combining these weighted factors and ranking careers based on the highest overall match.

> **Note**
>
> Artificial Intelligence is **not used to determine career recommendations**. The recommendation engine is completely deterministic and functions independently of any AI service. Google Gemini is used only to generate optional explanations, personalized career insights, and roadmap descriptions, allowing the core recommendation system to work even without an API key.

---

## Future Enhancements
* **O\*NET API Integration**: Fetch live market data, job openings, and updating salaries.
* **Interactive Skill Assessment**: Include objective micro-quizzes to verify skill claims.
* **Social & Mentorship Features**: Allow students to share roadmap milestones with mentors.
* **Job Board Matching**: Connect students with entry-level internship opportunities matching their top recommendations.
* Expand the career database with additional emerging domains and specialization tracks.
* AI-powered resume analysis with personalized improvement recommendations.

---

## Acknowledgements

This project was developed as part of an academic software engineering initiative to demonstrate full-stack web development, recommendation systems, AI integration, and modern software architecture.

It showcases the application of Python, Flask, SQLite, Chart.js, and Google Gemini to build an intelligent career guidance platform focused on providing meaningful and personalized career recommendations.

We hope this project serves as a useful reference for students, developers, and anyone interested in building AI-assisted educational applications.

⭐ If you found this project interesting, consider giving it a star on GitHub!

---

## License

This project is intended for educational and portfolio purposes.

---