from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors
import matplotlib.pyplot as plt
from rapidfuzz import process
from src.spotify_api import fetch_song_features

def build_model(df):
    features = df[['danceability', 'energy', 'valence', 'tempo']]

    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)

    model = NearestNeighbors(metric='cosine', algorithm='brute')
    model.fit(scaled_features)

    return model, scaled_features,scaler


def get_mood_filter(df, mood):
    mood = mood.lower()

    if mood == "happy":
        return df[(df['valence'] > 0.6) & (df['energy'] > 0.5)]

    elif mood == "sad":
        return df[(df['valence'] < 0.4) & (df['energy'] < 0.5)]

    elif mood == "energetic":
        return df[(df['energy'] > 0.7)]

    elif mood == "calm":
        return df[(df['energy'] < 0.4)]

    elif mood == "romantic":
        return df[(df['valence'] > 0.5) & (df['energy'] < 0.6)]

    else:
        return df  

def generate_mood_playlist(df, mood, size=20):
    filtered_df = get_mood_filter(df, mood)

    # fallback if too few songs
    if len(filtered_df) < size:
        filtered_df = df

    sampled = filtered_df.sample(n=min(size, len(filtered_df)))

    return sampled[['song_name', 'singer']]

def recommend_songs(song_name, df, model, feature_matrix, scaler, top_n=10):

    matches = df[df['song_name'].str.lower() == song_name.lower()]

    if not matches.empty:
        idx = matches.index[0]

    else:
        # ---- 2. Fuzzy Match ----
        idx = fuzzy_match(song_name, df)

        if idx is None:
            return f"Song '{song_name}' not found."

    # ---- 3. Get Recommendations ----
    distances, indices = model.kneighbors(
        [feature_matrix[idx]], n_neighbors=top_n + 1
    )

    song_indices = indices[0][1:]  # skip input song itself

    return df.iloc[song_indices][['song_name', 'singer']]

def fuzzy_match(song_name, df):
    choices = df['song_name'].tolist()

    match, score, idx = process.extractOne(song_name, choices)

    if score >= 10:  # threshold
        return idx

    return None

def plot_similarity(song_name, df, model, feature_matrix, top_n=5):
    matches = df[df['song_name'].str.lower() == song_name.lower()]

    if matches.empty:
        print("Song not found")
        return

    idx = matches.index[0]

    distances, indices = model.kneighbors(
        [feature_matrix[idx]], n_neighbors=top_n + 1
    )

    # Remove the input song itself
    distances = distances[0][1:]
    indices = indices[0][1:]

    song_names = df.iloc[indices]['song_name'].values

    # ---- Plot ----
    plt.figure()
    plt.plot(song_names, distances, marker='o')

    plt.xlabel("Recommended Songs")
    plt.ylabel("Cosine Distance (Similarity)")
    plt.title(f"Similarity Graph for '{song_name}'")

    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.show()