
import streamlit as st
import base64
from html import escape
from recommender import df, recommend, personalized_recommend

# Page configuration
st.set_page_config(
    page_title="VizPlay",
    page_icon="logo.png",
    layout="wide"
)

# Load CSS
with open("style.css", encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# Session State initialization
if "selected_video" not in st.session_state:
    st.session_state.selected_video = None

if "watch_history" not in st.session_state:
    st.session_state.watch_history = []

if "liked_videos" not in st.session_state:
    st.session_state.liked_videos = []

# VizPlay branding
with open("logo.png", "rb") as f:
    logo = base64.b64encode(f.read()).decode()

st.markdown(f"""
    <div class="brand-header">
        <img src="data:image/png;base64,{logo}">
        <h1 class="brand-title">VizPlay</h1>
    </div>

    <p class="brand-tagline">
        Discover. Watch. Personalize.
    </p>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("Menu")


def reset_video():
    st.session_state.selected_video = None


page = st.sidebar.radio(
    "Navigation",
    ["Home", "Recommendations", "History", "Liked Videos"],
    on_change=reset_video
)


# ==========================================
# WATCH PAGE
# ==========================================

if st.session_state.selected_video is not None:

    video = df[
        df["video_id"] == st.session_state.selected_video
    ].iloc[0]

    # Add video to watch history
    if video["video_id"] not in st.session_state.watch_history:
        st.session_state.watch_history.append(video["video_id"])

    # Back button
    if st.button("← Back"):
        st.session_state.selected_video = None
        st.rerun()

    left, right = st.columns([7, 3])

    # Video player
    with left:
        st.video(video["video_url"])
        st.header(video["title"])
        st.caption(video["category"])

        # Like and Unlike functionality
        if video["video_id"] in st.session_state.liked_videos:

            if st.button("❤️ Liked"):
                st.session_state.liked_videos.remove(
                    video["video_id"]
                )
                st.rerun()

        else:

            if st.button("🤍 Like"):
                st.session_state.liked_videos.append(
                    video["video_id"]
                )
                st.rerun()

        with st.expander("Video Description"):
            st.write(video["description"])

    # Related video recommendations
    with right:
        st.subheader("Recommended Videos")

        recommendations = recommend(video["video_id"])

        if not recommendations:
            st.info("No similar videos found.")

        for video_id in recommendations:

            rec_video = df[
                df["video_id"] == video_id
            ].iloc[0]

            with st.container(border=True):

                thumbnail, details = st.columns([4, 6])

                with thumbnail:
                    st.image(rec_video["thumbnail_url"])

                with details:
                    st.markdown(f"**{rec_video['title']}**")
                    st.caption(rec_video["category"])

                    if st.button(
                        "▶ Watch",
                        key=f"rec_{video_id}"
                    ):
                        st.session_state.selected_video = video_id
                        st.rerun()

    st.stop()


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    if st.session_state.watch_history or st.session_state.liked_videos:

        st.header("✨ For You")
        st.caption("Recommended based on your watch history and likes")

        personalized = personalized_recommend(
            st.session_state.watch_history,
            st.session_state.liked_videos
        )

        if not personalized:
            st.info("No new personalized recommendations available.")

        else:
            cols = st.columns(5)

            for i, video_id in enumerate(personalized[:5]):

                matches = df[df["video_id"] == video_id]

                if matches.empty:
                    continue

                rec_video = matches.iloc[0]

                with cols[i]:
                    with st.container(border=True):

                        st.image(rec_video["thumbnail_url"])

                        st.markdown(
                            f'<div class="video-title">{escape(rec_video["title"])}</div>',
                            unsafe_allow_html=True
                        )

                        st.caption(rec_video["category"])

                        if st.button(
                            "▶ Watch",
                            key=f"personal_{video_id}",
                            use_container_width=True
                        ):
                            st.session_state.selected_video = video_id
                            st.rerun()

        st.divider()

    # Explore Videos section
    st.header("Explore Videos")

    # Search bar
    search = st.text_input("Search videos")

    filtered_df = df[df["title"].str.contains(
        search,
        case=False,
        regex=False
    )]

    # Category filter
    categories = ["All"] + sorted(
        df["category"].unique().tolist()
    )

    selected_category = st.pills(
        "Category",
        categories,
        selection_mode="single",
        default="All",
        label_visibility="collapsed"
)

    if selected_category and selected_category != "All":
        filtered_df = filtered_df[
            filtered_df["category"] == selected_category
        ]

    # No search results
    if filtered_df.empty:
        st.info("No videos found.")

    st.caption(f"{len(filtered_df)} videos available")

    # Video card grid
    for i in range(0, len(filtered_df), 3):

        cols = st.columns(3)

        for j in range(3):

            if i + j < len(filtered_df):

                video = filtered_df.iloc[i + j]

                with cols[j]:

                    with st.container(border=True):

                        st.image(video["thumbnail_url"])

                        st.markdown(
    f'<div class="video-title">{video["title"]}</div>',
    unsafe_allow_html=True
)

                        st.caption(video["category"])

                        if st.button(
                            "▶ Watch",
                            key=video["video_id"],
                            use_container_width=True
                        ):
                            st.session_state.selected_video = video["video_id"]
                            st.rerun()




elif page == "Recommendations":

    st.header("Video Recommendations")

    selected_video = st.selectbox(
        "Select a video",
        df["video_id"],
        format_func=lambda x: df[
            df["video_id"] == x
        ].iloc[0]["title"]
    )

    if st.button("Recommend"):

        recommendations = recommend(selected_video)

        for video_id in recommendations:

            rec_video = df[
                df["video_id"] == video_id
            ].iloc[0]

            st.write(rec_video["title"])




elif page == "History":

    st.header("Watch History")

    history_df = df[df["video_id"].isin(
        st.session_state.watch_history
    )]

    st.caption(f"{len(history_df)} videos watched")

    if history_df.empty:
        st.info("You haven't watched any videos yet.")

    else:
        if st.button("Clear History"):
            st.session_state.watch_history.clear()
            st.rerun()

    for index, video in history_df.iterrows():

        with st.container(border=True):

            thumbnail, details = st.columns([2, 5])

            with thumbnail:
                st.image(video["thumbnail_url"])

            with details:
                st.subheader(video["title"])
                st.caption(video["category"])

                if st.button(
                    "▶ Watch Again",
                    key=f"history_{video['video_id']}"
                ):
                    st.session_state.selected_video = video["video_id"]
                    st.rerun()




elif page == "Liked Videos":

    st.header("Liked Videos")

    liked_df = df[df["video_id"].isin(
        st.session_state.liked_videos
    )]

    st.caption(f"{len(liked_df)} liked videos")

    if liked_df.empty:
        st.info("You haven't liked any videos yet.")

    for index, video in liked_df.iterrows():

        with st.container(border=True):

            thumbnail, details = st.columns([2, 5])

            with thumbnail:
                st.image(video["thumbnail_url"])

            with details:
                st.subheader(video["title"])
                st.caption(video["category"])

                watch_col, unlike_col = st.columns(2)

                with watch_col:
                    if st.button(
                        "▶ Watch",
                        key=f"liked_{video['video_id']}"
                    ):
                        st.session_state.selected_video = video["video_id"]
                        st.rerun()

                with unlike_col:
                    if st.button(
                        "❤️ Unlike",
                        key=f"unlike_{video['video_id']}"
                    ):
                        st.session_state.liked_videos.remove(video["video_id"])
                        st.rerun()
