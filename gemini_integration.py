import os
import google.generativeai as genai
import json
import pandas as pd

# Configure the Google Generative AI with the API key
genai.configure(api_key=os.environ['GOOGLE_API_KEY'])

def get_ai_movie_info(movie_title):
    """
    Use Google's Gemini API to get information about a movie.
    
    Args:
        movie_title (str): The title of the movie to get information about.
        
    Returns:
        dict: A dictionary containing the movie information.
    """
    try:
        prompt = f"""
        Provide detailed information about the movie "{movie_title}" in JSON format.
        Include the following fields:
        - title (exact movie title)
        - overview (plot summary)
        - genres (comma-separated list)
        - director (name of director)
        - actors (comma-separated list of main actors)
        - release_year (year of release)
        - rating (average rating out of 10 if available)
        
        Output the response as valid JSON only, with no additional text.
        """
        
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(prompt)
        
        # Parse the JSON response
        json_str = response.text.strip()
        
        # Remove any markdown formatting if present
        if json_str.startswith("```json"):
            json_str = json_str.replace("```json", "").replace("```", "").strip()
        elif json_str.startswith("```"):
            json_str = json_str.replace("```", "").strip()
            
        movie_data = json.loads(json_str)
        return movie_data
    
    except Exception as e:
        print(f"Error getting movie info from Gemini: {str(e)}")
        return {
            "title": movie_title,
            "overview": "Failed to retrieve movie information.",
            "genres": "Unknown",
            "director": "Unknown",
            "actors": "Unknown",
            "release_year": "Unknown",
            "rating": "Unknown"
        }

def get_ai_movie_recommendations(movie_title, n_recommendations=5):
    """
    Use Google's Gemini API to get movie recommendations based on a movie title.
    
    Args:
        movie_title (str): The title of the movie to get recommendations for.
        n_recommendations (int): The number of recommendations to return.
        
    Returns:
        list: A list of dictionaries containing movie recommendations.
    """
    try:
        prompt = f"""
        Provide {n_recommendations} movie recommendations similar to "{movie_title}" in JSON format.
        For each recommended movie, include:
        - title (exact movie title)
        - overview (brief plot summary)
        - genres (comma-separated list)
        - director (name of director)
        - similarity_reasons (why this movie is similar to the original, max 2 sentences)
        
        Format the response as a JSON array of objects with these fields.
        Output the response as valid JSON only, with no additional text.
        """
        
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(prompt)
        
        # Parse the JSON response
        json_str = response.text.strip()
        
        # Remove any markdown formatting if present
        if json_str.startswith("```json"):
            json_str = json_str.replace("```json", "").replace("```", "").strip()
        elif json_str.startswith("```"):
            json_str = json_str.replace("```", "").strip()
            
        recommendations = json.loads(json_str)
        return recommendations
    
    except Exception as e:
        print(f"Error getting recommendations from Gemini: {str(e)}")
        return [{
            "title": f"Recommendation {i+1}",
            "overview": "Failed to retrieve recommendations.",
            "genres": "Unknown",
            "director": "Unknown",
            "similarity_reasons": "Error occurred during recommendation."
        } for i in range(n_recommendations)]

def convert_ai_movie_to_dataframe(movie_data):
    """
    Convert the movie data from Gemini to a pandas DataFrame format compatible
    with the existing movie recommender system.
    
    Args:
        movie_data (dict): The movie data from Gemini.
        
    Returns:
        pd.DataFrame: A DataFrame containing the movie data.
    """
    data = {
        'movieId': [1],
        'title': [movie_data.get('title', 'Unknown')],
        'genres': [movie_data.get('genres', 'Unknown')],
        'overview': [movie_data.get('overview', 'Unknown')],
        'director': [movie_data.get('director', 'Unknown')],
        'actors': [movie_data.get('actors', 'Unknown')],
        'release_year': [movie_data.get('release_year', 'Unknown')],
        'rating': [movie_data.get('rating', 'Unknown')]
    }
    
    return pd.DataFrame(data)

def convert_ai_recommendations_to_dataframe(recommendations):
    """
    Convert the recommendations from Gemini to a pandas DataFrame.
    
    Args:
        recommendations (list): The list of recommendation dictionaries from Gemini.
        
    Returns:
        pd.DataFrame: A DataFrame containing the recommendations.
    """
    data = {
        'movieId': list(range(1, len(recommendations) + 1)),
        'title': [rec.get('title', 'Unknown') for rec in recommendations],
        'genres': [rec.get('genres', 'Unknown') for rec in recommendations],
        'overview': [rec.get('overview', 'Unknown') for rec in recommendations],
        'director': [rec.get('director', 'Unknown') for rec in recommendations],
        'similarity_reasons': [rec.get('similarity_reasons', 'Unknown') for rec in recommendations]
    }
    
    # Add actors if available
    if 'actors' in recommendations[0]:
        data['actors'] = [rec.get('actors', 'Unknown') for rec in recommendations]
    
    return pd.DataFrame(data)