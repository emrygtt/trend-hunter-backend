from pytrends.request import TrendReq

def fetch_google_trends(keyword: str):

    pytrends = TrendReq(hl="en-US", tz=360)
    pytrends.build_payload([keyword], cat=0, timeframe="now 7-d")

    data = pytrends.interest_over_time()

    if data.empty:
        return {"keyword": keyword, "trend": []}

    trend_data = [
        {"date": str(idx), "value": int(row[keyword])}
        for idx, row in data.iterrows()
    ]

    return {
        "keyword": keyword,
        "trend": trend_data
    }
