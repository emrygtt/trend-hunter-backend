from fastapi import APIRouter, Query
from app.services.trends import (
    get_interest_over_time,
    get_related_queries,
    get_trending_searches
)

router = APIRouter(prefix="/google", tags=["Google Trends"])


@router.get("/interest")
def interest(keyword: str = Query(...)):
    return {
        "keyword": keyword,
        "interest": get_interest_over_time(keyword)
    }


@router.get("/related")
def related(keyword: str = Query(...)):
    return {
        "keyword": keyword,
        "related": get_related_queries(keyword)
    }


@router.get("/trending")
def trending():
    return {
        "trending": get_trending_searches()
    }
