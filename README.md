# ▶ VizPlay — Intelligent Video Recommendation Platform

**Discover. Watch. Personalize.**

VizPlay is a machine learning-powered video recommendation platform that provides personalized video suggestions based on user interests, watch history and liked videos.

## Features

- YouTube Data API integration
- Content-based video recommendations
- Personalized For You feed
- Weighted recommendations based on user activity
- Integrated YouTube video playback
- Video search and category filtering
- Watch history management
- Like and Unlike functionality
- Interactive dark-themed user interface
- Cached recommendation engine

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application |
| Pandas | Data manipulation |
| NumPy | Numerical computations |
| Scikit-learn | Recommendation engine |
| TF-IDF | Text feature extraction |
| Cosine Similarity | Video similarity calculation |
| YouTube Data API v3 | Video metadata collection |
| HTML & CSS | UI customization |
| uv | Dependency management |

## Machine Learning Approach

VizPlay uses content-based filtering to recommend videos.

1. Video titles, descriptions, categories and keywords are combined.
2. TF-IDF vectorization converts textual features into numerical vectors.
3. Cosine similarity calculates relationships between videos.
4. Videos are ranked according to their similarity scores.
5. Personalized recommendations incorporate watch history and liked videos.

### Personalized Recommendation Weights

| User activity | Weight |
|---|---:|
| Watched video | 1 |
| Liked video | 3 |
| Watched and liked video | 4 |

Previously watched videos and videos with zero recommendation scores are excluded from the personalized feed.

## Project Structure

```
VizPlay/
├── .streamlit/
│   └── config.toml
├── app.py
├── recommender.py
├── fetch_videos.py
├── youtube_videos.csv
├── style.css
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Installation

Install the project dependencies:

```bash
uv sync
```

Run the application:

```bash
uv run python -m streamlit run app.py
```

### Fetching Video Data

To refresh the video dataset, enable YouTube Data API v3 and create a local `.env` file containing:

```env
YOUTUBE_API_KEY=your_api_key
```

Run:

```bash
uv run python fetch_videos.py
```

Never commit your API key or `.env` file to GitHub.

## Current Limitations

- Watch history and liked videos are stored temporarily using Session State.
- Recommendations are limited to the collected video dataset.
- Video playback depends on YouTube embedding availability.
- Personalization requires initial user activity.

## Future Enhancements

- Permanent database storage
- User authentication
- Collaborative filtering
- Hybrid recommendation system
- Dynamic video discovery
- Viewing behaviour analytics

## Author

**Ashish Anand Jadhav**

B.Sc. Computer Science Graduate | Data Analytics & Data Science