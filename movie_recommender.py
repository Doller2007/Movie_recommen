import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils import extract_features, preprocess_data

class MovieRecommender:
    """
    A content-based movie recommender system using TF-IDF and cosine similarity.
    """
    
    def __init__(self, data):
        """
        Initialize the movie recommender with a dataset.
        
        Args:
            data (pd.DataFrame): The movie dataset with at least 'title' and some content features.
        """
        self.data = data
        self.preprocessed_data = preprocess_data(data)
        self.feature_text = extract_features(self.preprocessed_data)
        self.indices = pd.Series(self.preprocessed_data.index, index=self.preprocessed_data['title'])
        
        # Create TF-IDF vectorizer and fit it to the feature text
        self.tfidf = TfidfVectorizer(
            max_features=5000,
            stop_words='english',
            use_idf=True,
            min_df=2,
            max_df=0.85
        )
        
        # Create the TF-IDF matrix
        self.tfidf_matrix = self.tfidf.fit_transform(self.feature_text)
        
        # Compute the cosine similarity matrix
        self.cosine_sim = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)
    
    def recommend(self, movie_title, n_recommendations=5):
        """
        Recommend movies similar to the given movie title.
        
        Args:
            movie_title (str): The title of the movie to find recommendations for.
            n_recommendations (int): Number of recommendations to return.
            
        Returns:
            list: A list of tuples (movie_title, similarity_score) sorted by similarity.
        """
        # Get the index of the movie that matches the title
        try:
            idx = self.indices[movie_title]
        except KeyError:
            return []
        
        # Get the pairwise similarity scores of all movies with that movie
        if isinstance(idx, pd.Series):
            # If multiple movies have the same title, use the first one
            idx = idx.iloc[0]
            
        sim_scores = list(enumerate(self.cosine_sim[idx]))
        
        # Sort the movies based on the similarity scores
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
        # Get the scores of the n most similar movies (excluding the movie itself)
        sim_scores = sim_scores[1:n_recommendations+1]
        
        # Get the movie indices
        movie_indices = [i[0] for i in sim_scores]
        
        # Return the top n most similar movies with their similarity scores
        recommendations = [
            (self.preprocessed_data['title'].iloc[i], sim_scores[j][1]) 
            for j, i in enumerate(movie_indices)
        ]
        
        return recommendations
    
    def get_movie_info(self, movie_title):
        """
        Get information about a specific movie.
        
        Args:
            movie_title (str): The title of the movie.
            
        Returns:
            pd.Series: A series containing the movie information.
        """
        try:
            return self.preprocessed_data[self.preprocessed_data['title'] == movie_title].iloc[0]
        except (KeyError, IndexError):
            return None
