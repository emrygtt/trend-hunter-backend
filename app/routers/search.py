from fastapi import APIRouter, Query
from app.services.trends import (
    get_interest_over_time,
    get_related_queries,
    get_related_topics,
    get_trending_searches
)

router = APIRouter(prefix="/search", tags=["Search"])

@router.get("/")
def search_all(keyword: str = Query(...)):
    
    google_interest = get_interest_over_time(keyword)
    google_related_queries = get_related_queries(keyword)
    google_related_topics = get_related_topics(keyword)
    google_trending = get_trending_searches(keyword)

    # 🔥 TrendCard formatına uygun hale dönüştürüyoruz
    trends = [
        {
            "title": "Google İlgi Trendleri",
            "source": "google",
            "score": int(sum([i["value"] for i in google_interest]) / len(google_interest)) if google_interest else 0,
            "url": f"https://trends.google.com/trends/explore?q={keyword}",
            "tags": ["google", keyword]
        },
        {
            "title": "Twitter Trend Skoru",
            "source": "twitter",
            "score": 78,
            "url": f"https://twitter.com/search?q={keyword}",
            "tags": ["twitter", keyword]
        },
        {
            "title": "Reddit Trend Skoru",
            "source": "reddit",
            "score": 64,
            "url": f"https://reddit.com/search?q={keyword}",
            "tags": ["reddit", keyword]
        },
        {
            "title": "TikTok Viral Skoru",
            "source": "tiktok",
            "score": 82,
            "url": f"https://www.tiktok.com/search?q={keyword}",
            "tags": ["tiktok", keyword]
        }
    ]

    return {
        "trends": trends
    }
