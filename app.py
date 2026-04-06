import streamlit as st
import pandas as pd

from src.data_loader import load_data
from src.preprocess import preprocess_data
from src.content_model import build_model, recommend_songs
from src.content_model import generate_mood_playlist

# ---- Page Config ----
st.set_page_config(page_title="Music Recommender", layout="centered")

# ---- Load Data ----
@st.cache_data
def get_data():
    df = load_data("data/all_languages_songs.csv")
    df = preprocess_data(df)
    return df

df = get_data()

# ---- Build Model ----
@st.cache_resource
def get_model(df):
    return build_model(df)

model, feature_matrix, scaler = get_model(df)

# ---- Custom UI ----
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stTextInput input {
        border-radius: 10px;
        padding: 10px;
    }
    .stButton button {
        border-radius: 10px;
        background-color: #1DB954;
        color: white;
        font-weight: bold;
        height: 3em;
        width: 100%;
    }
    </style>
""", unsafe_allow_html=True)

# ---- Title ----
st.title("🎵 Music Recommendation System")
st.write("Find songs similar to your favorite track")

# ---- Input Layout ----
col1, col2 = st.columns([3, 1])

with col1:
    song = st.text_input("Enter song name")

with col2:
    st.write("")
    st.write("")
    recommend_btn = st.button("Recommend", key="recommend")

# ---- Recommendation ----
if recommend_btn:
    if song:
        results = recommend_songs(song, df, model, feature_matrix, scaler)

        st.subheader("Recommended Songs")

        for _, row in results.iterrows():
            st.markdown(f"""
            <div style="
                background-color:#1e1e1e;
                padding:12px;
                border-radius:10px;
                margin-bottom:10px;">
                    
            <b style="color:#ffffff;">{row['song_name']}</b><br>
            <span style="color:#aaaaaa;">{row['singer']}</span>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.warning("Please enter a song name")

# ---- Mood Playlist Section ----
st.subheader("🎧 Generate Playlist by Mood")

mood = st.selectbox(
    "Select Mood",
    ["Happy", "Sad", "Energetic", "Calm", "Romantic"]
)

playlist_btn = st.button("Generate Playlist", key="playlist")

# ---- Playlist Logic ----
if playlist_btn:
    playlist = generate_mood_playlist(df, mood.lower(), size=15)

    # shuffle for better experience
    playlist = playlist.sample(frac=1)

    st.subheader(f"{mood} Playlist")

    for _, row in playlist.iterrows():
        st.markdown(f"""
        <div style="
            background-color:#1e1e1e;
            padding:12px;
            border-radius:10px;
            margin-bottom:10px;">
                
        <b style="color:#ffffff;">{row['song_name']}</b><br>
        <span style="color:#aaaaaa;">{row['singer']}</span>
        </div>
        """, unsafe_allow_html=True)