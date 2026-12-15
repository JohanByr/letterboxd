import json, os, re, feedparser, requests

RSS_URL = "https://letterboxd.com/johan_byr/rss/"
TMDB_KEY = os.environ.get("TMDB_API_KEY", "")
DB_FILE = "movies.json"

movies = json.load(open(DB_FILE, encoding="utf-8")) if os.path.exists(DB_FILE) else []
by_title = {m["title"].lower(): m for m in movies}

feed = feedparser.parse(RSS_URL)
for entry in feed.entries:
    title = entry.get("letterboxd_filmtitle")
    year = entry.get("letterboxd_filmyear")
    rating = entry.get("letterboxd_memberrating")
    watched_date = entry.get("letterboxd_watcheddate")
    if not title:
        continue

    key = title.lower()
    item = by_title.get(key, {
        "id": f"rss_{abs(hash(key))}",
        "title": title,
        "year": int(year) if year else None,
        "status": "watched",
        "inWheel": False,
        "isTop4": False,
        "lists": []
    })
    item["status"] = "watched"
    if rating:
        item["rating"] = float(rating)
    if watched_date:
        item["watchedDate"] = watched_date

    # Enrichissement TMDB automatique si clé configurée dans GitHub Secrets
    if TMDB_KEY and not item.get("tmdbId"):
        r = requests.get("https://api.themoviedb.org/3/search/movie", params={
            "api_key": TMDB_KEY, "query": title, "year": year, "language": "fr-FR"
        }).json()
        if r.get("results"):
            hit = r["results"][0]
            item["tmdbId"] = hit["id"]
            item["tmdbRating"] = round(hit.get("vote_average", 0), 1)
            item["overview"] = hit.get("overview", "")
            if hit.get("poster_path"):
                item["poster"] = f"https://image.tmdb.org/t/p/w500{hit['poster_path']}"

    by_title[key] = item

with open(DB_FILE, "w", encoding="utf-8") as f:
    json.dump(list(by_title.values()), f, ensure_ascii=False, indent=2)