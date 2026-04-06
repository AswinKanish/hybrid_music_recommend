from src.data_loader import load_data
from src.preprocess import preprocess_data
from src.content_model import build_model, recommend_songs
from src.content_model import plot_similarity


def main():
    df = load_data("data/all_languages_songs.csv")
    df = preprocess_data(df)

    model, feature_matrix,scaler = build_model(df)

    song = input("Enter a song name: ")
    results = recommend_songs(song, df, model, feature_matrix,scaler)

    print("\nRecommended Songs:\n")
    print(results)
    #plot_similarity("Shape of You", df, model, feature_matrix)

if __name__ == "__main__":
    main()