import requests
import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("YOUTUBE_API_KEY")

url = "https://www.googleapis.com/youtube/v3/search"

categories = {
    "Programming": "Python programming tutorial",
    "Gaming": "Gaming gameplay",
    "Music": "Music videos",
    "AI": "Artificial intelligence tutorial",
    "Anime": "Anime clips",
    "Automotive": "Supercar reviews",
    "Sports": "Sports highlights",
    "Technology": "Technology reviews"
}

videos = []

for category, query in categories.items():

    params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": 20,
        "videoEmbeddable": "true",
        "key": api_key
    }

    response = requests.get(url, params=params, timeout=30)

    data = response.json()

    if response.status_code != 200:
        print(f"Failed to fetch {category}")
        continue

    for item in data["items"]:

        video_id = item["id"]["videoId"]
        snippet = item["snippet"]

        videos.append({
            "video_id": video_id,
            "title": snippet["title"],
            "description": snippet["description"],
            "category": category,
            "tags": query,
            "video_url": f"https://www.youtube.com/watch?v={video_id}",
            "thumbnail_url": snippet["thumbnails"]["high"]["url"]
        })

    print(f"Fetched {category} videos")

df = pd.DataFrame(videos)

df = df.drop_duplicates(subset="video_id")

df.to_csv("youtube_videos.csv", index=False)

print(f"Total videos collected: {len(df)}")