# TOERS — Time-Optimized Entertainment Recommendation System

> Find the best anime worth your time, ranked by data-driven ROI scores.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green?logo=fastapi)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 🎯 Project Overview

**TOERS** is a lightweight, SEO-driven web application that helps users identify high-value entertainment (anime, movies, series) based on:

- **Time investment** — How many hours does it take?
- **Content quality** — What's the community rating?
- **Viewing experience** — Is it fast-paced, psychological, filler-free?

The system calculates an **ROI (Return on Investment) Score** for each title using the formula:

```
ROI = (Rating × Popularity) / Duration
```

Higher ROI = more entertainment value per hour watched.

---

## 🏗️ Architecture

```
User Request → HTML Frontend → FastAPI Backend → JSON Data → Rendered Page
```

### Component Breakdown

| Layer      | Technology          | Role                                     |
|------------|---------------------|------------------------------------------|
| Frontend   | HTML5 + Tailwind CSS| Semantic structure, responsive design    |
| Backend    | Python / FastAPI    | Routing, ROI calculation, template render|
| Data       | JSON (MVP)          | Static data storage                      |
| Templates  | Jinja2              | Server-side HTML rendering               |

---

## 📁 File Structure

```
/project
├── main.py              # FastAPI application
├── data.json            # Anime dataset
├── requirements.txt     # Python dependencies
├── templates/
│   ├── base.html        # Base layout template
│   ├── index.html       # Homepage
│   └── category.html    # Category listing page
├── static/
│   └── styles.css       # Custom CSS styles
├── sitemap.xml          # SEO sitemap
├── robots.txt           # Search engine directives
└── README.md            # This file
```

---

## 🚀 Setup Instructions

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/toers.git
cd toers

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the server
python main.py
```

The server will start at **http://127.0.0.1:8000**

---

## 📂 Available Routes

| Route                    | Description                        |
|--------------------------|------------------------------------|
| `/`                      | Homepage with top picks            |
| `/anime-under-10-hours`  | Anime under 10 hours              |
| `/anime-under-20-hours`  | Anime under 20 hours              |
| `/no-filler-anime`       | Zero-filler anime                 |
| `/fast-paced-anime`      | High-intensity anime              |
| `/psychological-anime`   | Mind-bending anime                |
| `/sitemap.xml`           | XML sitemap for SEO               |
| `/robots.txt`            | Search engine directives          |

---

## 🔮 Future Improvements

- **Phase 2**: MongoDB integration for scalable storage
- **Phase 3**: Admin panel with CRUD operations
- **Phase 4**: SEO scaling with dynamic page generation
- **Future**: User authentication, watchlists, ML-powered recommendations, Redis caching

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.