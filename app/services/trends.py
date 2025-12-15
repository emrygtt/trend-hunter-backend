from pytrends.request import TrendReq

pytrend = TrendReq(hl="tr-TR", tz=180)


# 📌 Google Interest Over Time
def get_interest_over_time(keyword: str):
    try:
        pytrend.build_payload([keyword], timeframe="now 7-d")

        data = pytrend.interest_over_time()

        if "isPartial" in data.columns:
            data = data.drop("isPartial", axis=1)

        return [
            {"time": str(index.date()), "value": int(row[keyword])}
            for index, row in data.iterrows()
        ]
    except Exception as e:
        print("Google Trends ERROR:", e)
        return []


# 📌 Related Queries
def get_related_queries(keyword: str):
    try:
        pytrend.build_payload([keyword], timeframe="now 7-d")
        data = pytrend.related_queries()
        top = data.get(keyword, {}).get("top")

        if top is None:
            return []

        return [
            {"query": row["query"], "value": int(row["value"])}
            for _, row in top.iterrows()
        ]
    except Exception as e:
        print("Google Trends ERROR:", e)
        return []


# 📌 Related Topics
def get_related_topics(keyword: str):
    try:
        pytrend.build_payload([keyword], timeframe="now 7-d")
        data = pytrend.related_topics()
        top = data.get(keyword, {}).get("top")

        if top is None:
            return []

        return [
            {"topic": row["topic_title"], "value": int(row["value"])}
            for _, row in top.iterrows()
        ]
    except Exception as e:
        print("Google Trends ERROR:", e)
        return []


# 📌 Trending Searches (Fallback supported)
def get_trending_searches(keyword: str):
    try:
        pytrend.build_payload([keyword], timeframe="now 1-d")
        trending = pytrend.trending_searches(pn="turkey")

        return trending[0].tolist() if not trending.empty else []
    except Exception as e:
        print("Google Trends ERROR:", e)
        return ["deprem", "hava durumu", "dolar", "altın", "seçim sonuçları"]
