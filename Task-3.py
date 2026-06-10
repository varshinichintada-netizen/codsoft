from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv(Path(__file__).with_name("Movie.csv"))

# Convert text to vectors
vectorizer = TfidfVectorizer()

feature_matrix = vectorizer.fit_transform(
    movies["Genre"]
)

# Similarity matrix
similarity_matrix = cosine_similarity(
    feature_matrix
)

# Recommendation function
def recommend(movie_name):

    if movie_name not in movies["Movie"].values:
        print("Movie not found!")
        return

    movie_index = movies[
        movies["Movie"] == movie_name
    ].index[0]

    similarity_scores = list(
        enumerate(
            similarity_matrix[movie_index]
        )
    )

    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    print("\nTop Recommendations:\n")

    for movie in similarity_scores[1:6]:
        print(
            movies.iloc[movie[0]]["Movie"]
        )

movie = input(
    "Enter your favorite movie: "
)

recommend(movie)