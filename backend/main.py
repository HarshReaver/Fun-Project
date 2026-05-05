"""
TOERS - Time-Optimized Entertainment Recommendation System
Main FastAPI application handling routing, data processing, and ROI calculation.
"""

import json
import math
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

# ── App Initialization ──────────────────────────────────────────────────────
app = FastAPI(
    title="TOERS",
    description="Time-Optimized Entertainment Recommendation System",
)

# Resolve paths relative to the project root (one level up from backend/)
BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent
FRONTEND_DIR = PROJECT_ROOT / "frontend"

# Mount static files from frontend/static/
app.mount("/static", StaticFiles(directory=FRONTEND_DIR / "static"), name="static")

# Initialize Jinja2 template engine pointing to frontend/templates/
templates = Jinja2Templates(directory=FRONTEND_DIR / "templates")


# ── Data Loading & Processing ────────────────────────────────────────────────

def load_data() -> list[dict]:
    """Load anime data from JSON file and compute ROI for each entry."""
    with open(BASE_DIR / "data.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    # Calculate ROI score for each item
    for item in data:
        item["roi_score"] = compute_roi(
            item["rating"], item["popularity"], item["duration"]
        )
        item["roi_label"] = classify_roi(item["roi_score"])

    return data


def compute_roi(rating: float, popularity: float, duration: float) -> float:
    """
    Calculate Return on Investment score for entertainment content.
    Formula: ROI = (Rating × Popularity) / Duration
    Higher ROI means better value for time spent.
    """
    if duration <= 0:
        return 0.0
    return round((rating * popularity) / duration, 2)


def classify_roi(roi: float) -> str:
    """Classify ROI score into human-readable labels."""
    if roi >= 5.0:
        return "Worth Your Time"
    elif roi >= 3.0:
        return "Decent"
    else:
        return "Skip"


# ── Category Definitions ────────────────────────────────────────────────────
# Each category maps to a filter function, SEO metadata, and description

CATEGORIES = {
    "anime-under-10-hours": {
        "title": "Best Anime Under 10 Hours | Quick Binge Picks",
        "h1": "Best Anime Under 10 Hours",
        "meta_description": "Discover the highest-rated anime you can finish in under 10 hours. Perfect for a weekend binge with maximum impact and zero filler.",
        "description": "Short on time? These anime deliver incredible stories in under 10 hours of total watch time. Perfect for a weekend binge — every minute counts.",
        "filter": lambda items: [i for i in items if i["duration"] <= 10],
        "icon": "⚡",
    },
    "anime-under-20-hours": {
        "title": "Best Anime Under 20 Hours | Mid-Length Masterpieces",
        "h1": "Best Anime Under 20 Hours",
        "meta_description": "Find the best anime under 20 hours. Longer stories, deeper worlds, but still respectful of your time. Curated by ROI score.",
        "description": "Want more depth without the 100-episode commitment? These anime clock in under 20 hours and deliver some of the best stories ever told.",
        "filter": lambda items: [i for i in items if i["duration"] <= 20],
        "icon": "🎯",
    },
    "no-filler-anime": {
        "title": "No Filler Anime | Pure Story, Zero Waste",
        "h1": "No Filler Anime",
        "meta_description": "Anime with no filler episodes. Every episode drives the plot forward. Curated list ranked by entertainment ROI.",
        "description": "Every episode matters. These anime have zero filler — pure, uninterrupted storytelling from start to finish.",
        "filter": lambda items: [i for i in items if "no-filler" in i["tags"]],
        "icon": "🎬",
    },
    "fast-paced-anime": {
        "title": "Fast-Paced Anime | Non-Stop Action & Thrills",
        "h1": "Fast-Paced Anime",
        "meta_description": "The best fast-paced anime that keep you on the edge of your seat. Non-stop action, tension, and excitement from episode one.",
        "description": "No slow starts, no dragging arcs. These anime hit the ground running and never let up. Buckle in.",
        "filter": lambda items: [i for i in items if "fast-paced" in i["tags"]],
        "icon": "🔥",
    },
    "psychological-anime": {
        "title": "Psychological Anime | Mind-Bending Masterpieces",
        "h1": "Psychological Anime",
        "meta_description": "Explore the best psychological anime that challenge your mind. Thrillers, mysteries, and deep character studies ranked by ROI.",
        "description": "For viewers who want more than action — these anime challenge your mind with complex characters, moral dilemmas, and plot twists you won't see coming.",
        "filter": lambda items: [i for i in items if "psychological" in i["tags"]],
        "icon": "🧠",
    },
}

# Preload data once at startup
ALL_DATA = load_data()


# ── Route Handlers ───────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
async def homepage(request: Request):
    """Render the homepage with featured categories and top picks."""
    # Get top 6 items by ROI score for the featured section
    top_picks = sorted(ALL_DATA, key=lambda x: x["roi_score"], reverse=True)[:6]

    return templates.TemplateResponse("index.html", {
        "request": request,
        "top_picks": top_picks,
        "categories": CATEGORIES,
        "title": "TOERS — Time-Optimized Entertainment Recommendations",
        "meta_description": "Find the best anime, ranked by entertainment ROI. Discover what's worth your time with data-driven recommendations.",
    })


@app.get("/{category_slug}", response_class=HTMLResponse)
async def category_page(request: Request, category_slug: str):
    """Render a category page with filtered and sorted content."""
    # Validate category exists
    if category_slug not in CATEGORIES:
        return templates.TemplateResponse("index.html", {
            "request": request,
            "top_picks": sorted(ALL_DATA, key=lambda x: x["roi_score"], reverse=True)[:6],
            "categories": CATEGORIES,
            "title": "TOERS — Time-Optimized Entertainment Recommendations",
            "meta_description": "Find the best anime, ranked by entertainment ROI.",
        })

    category = CATEGORIES[category_slug]
    filtered_items = category["filter"](ALL_DATA)

    # Sort by ROI score descending (best value first)
    filtered_items = sorted(filtered_items, key=lambda x: x["roi_score"], reverse=True)

    # Build list of related categories for internal linking (SEO)
    related = {k: v for k, v in CATEGORIES.items() if k != category_slug}

    return templates.TemplateResponse("category.html", {
        "request": request,
        "items": filtered_items,
        "category": category,
        "category_slug": category_slug,
        "related_categories": related,
        "title": category["title"],
        "meta_description": category["meta_description"],
    })


# ── SEO Routes ───────────────────────────────────────────────────────────────

@app.get("/sitemap.xml", response_class=Response)
async def sitemap():
    """Generate XML sitemap for search engine crawlers."""
    base_url = "https://toers.example.com"
    urls = [f"  <url><loc>{base_url}/</loc><priority>1.0</priority></url>"]
    for slug in CATEGORIES:
        urls.append(f"  <url><loc>{base_url}/{slug}</loc><priority>0.8</priority></url>")

    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += "\n".join(urls)
    xml += "\n</urlset>"

    return Response(content=xml, media_type="application/xml")


@app.get("/robots.txt", response_class=Response)
async def robots():
    """Serve robots.txt for search engine crawlers."""
    content = "User-agent: *\nAllow: /\nSitemap: https://toers.example.com/sitemap.xml\n"
    return Response(content=content, media_type="text/plain")


# ── Entry Point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
