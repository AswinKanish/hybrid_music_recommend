import spotipy 
from spotipy import Spotify
from spotipy.oauth2 import SpotifyClientCredentials

def fetch_song_features(song_name):
    sp = Spotify(auth_manager=SpotifyClientCredentials(
    client_id="b9764b4c71784a7db8999f3ed5db89c4",
    client_secret="1266dd9d58fb43bdb2d35fb0f04387ef"
))

    results = sp.search(q=song_name, type='track', limit=1)

    if not results['tracks']['items']:
        return None

    track = results['tracks']['items'][0]
    track_id = track['id']

    

    return {
        'song_name': track['name'],
        'singer': track['artists'][0]['name'],
        'danceability': track['danceability'],
        'energy': track['energy'],
        'valence': track['valence'],
        'tempo': track['tempo']
    }