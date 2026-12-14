import numpy as np
import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

@st.cache_resource
def load_model():

    df = pd.read_csv("youtube_videos.csv")
    df = df.fillna("")

    df["combined_features"] = (
        df["title"] + " " +
        df["description"] + " " +
        df["category"] + " " +
        df["tags"]
    )

    tfidf = TfidfVectorizer(stop_words="english")

    tfidf_matrix = tfidf.fit_transform(df["combined_features"])

    similarity = cosine_similarity(tfidf_matrix)

    return df, similarity


df, similarity = load_model()

def recommend(video_id):

    matches = df[df["video_id"] == video_id]

    if matches.empty:
        return []

    index = matches.index[0]

    scores = list(enumerate(similarity[index]))

    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recommendations = []

    for i in scores:
        if i[0] != index and i[1] > 0:
            recommendations.append(df.iloc[i[0]]["video_id"])

    return recommendations[:5]

def personalized_recommend(watch_history, liked_videos):

    scores = np.zeros(len(df))

    for video_id in watch_history:
        matches = df[df["video_id"] == video_id]

        if not matches.empty:
            index = matches.index[0]
            scores += similarity[index]

    for video_id in liked_videos:
        matches = df[df["video_id"] == video_id]

        if not matches.empty:
            index = matches.index[0]
            scores += similarity[index] * 3

    ranked_indices = np.argsort(scores)[::-1]

    recommendations = []

    for index in ranked_indices:
        video_id = df.iloc[index]["video_id"]

        if video_id not in watch_history and scores[index] > 0:
            recommendations.append(df.iloc[index]["video_id"])

    return recommendations[:10]
