#  MUSIC RECOMMENDATION SYSTEM
## OVERVIEW

This project is a content-based music recommendation system that suggests songs based on audio features such as danceability, energy, valence, and tempo. It also includes mood-based playlist generation for an enhanced user experience.
The system works efficiently on multilingual datasets and does not require user history.
  
  
##  FEATURES
1 Song-based recommendation using similarity  
2 Supports multiple language datasets  
3 Fuzzy search for handling incorrect inputs  
4 Mood-based playlist generation (Happy, Sad, Energetic, Calm, Romantic)  
5 Interactive UI using Streamlit  
6 ALGORITHM USED  
  
K-Nearest Neighbors (KNN)  
Cosine Similarity  
Feature Scaling (StandardScaler)  
  

##  PROJECT STRUCTURE
```
music_project/
│
├── data/
│   └── all_languages_songs.csv
│
├── src/
│   ├── data_loader.py
│   ├── preprocess.py
│   ├── content_model.py
│   ├── spotify_api.py
│   
│
├── app.py
├── main.py
├── requirements.txt
└── README.md
```
  
##  INSTALLATION
1. CLONE REPOSITORY
git clone https://github.com/your-username/music-recommender.git
cd music-recommender
2. CREATE VIRTUAL ENVIRONMENT
python -m venv venv
venv\Scripts\activate   # Windows
3. INSTALL DEPENDENCIES
pip install -r requirements.txt
  


##  USAGE
RUN STREAMLIT APP  
streamlit run app.py  
RUN CLI VERSION  
python main.py  
  

##  HOW IT WORKS
Load and preprocess dataset  
Extract audio features  
Normalize features using StandardScaler  
Apply KNN with cosine similarity  
Recommend top-N similar songs  
Generate playlists based on mood filters  
  
  
##  FEATURES USED
Danceability  
Energy  
Valence  
Tempo   
  

##  MOOD MAPPING
Mood	Criteria  
Happy	High valence & energy  
Sad	Low valence    
Energetic	High energy  
Calm	Low energy  
Romantic	Moderate valence & energy  
  

##  LIMITATIONS
No user personalization (no history-based learning)  
Depends on dataset quality  
Spotify API integration optional  
  

##  FUTURE ENHANCEMENTS
Hybrid recommendation system  
Deep learning-based recommendations  
Real-time Spotify integration  
User-based personalization  
