import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import os
from movie_recommender import MovieRecommender
from utils import load_sample_data, extract_features, preprocess_data

# Set page configuration
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide",
)

# Initialize session state variables
if 'recommender' not in st.session_state:
    st.session_state.recommender = None
if 'dataset' not in st.session_state:
    st.session_state.dataset = None
if 'recommendations' not in st.session_state:
    st.session_state.recommendations = None
if 'show_bollywood' not in st.session_state:
    st.session_state.show_bollywood = False
if 'favorites' not in st.session_state:
    st.session_state.favorites = []

# App title and description
st.title("🎬 Content-Based Movie Recommendation System")
st.markdown("""
This application recommends movies based on content similarity. 
Select a movie you like, and the system will recommend similar movies based on features 
like genre, director, actors, and plot keywords.
""")

# Sidebar for data loading options
st.sidebar.header("Data Options")
data_option = st.sidebar.radio(
    "Select Data Source:",
    ["Use Sample Dataset", "Upload Your Own Dataset"]
)

# Add filter options for Bollywood movies if sample dataset is used
if data_option == "Use Sample Dataset":
    st.sidebar.divider()
    st.sidebar.header("Filter Options")
    # Store value in session state
    st.session_state.show_bollywood = st.sidebar.checkbox(
        "Show Bollywood Movies", 
        value=st.session_state.show_bollywood
    )
    st.sidebar.markdown("_Toggle this option to focus on Bollywood movies in the selection._")

# Data loading
if data_option == "Use Sample Dataset":
    if st.session_state.dataset is None or st.session_state.recommender is None:
        with st.spinner("Loading sample movie dataset..."):
            data = load_sample_data()
            if data is not None:
                st.session_state.dataset = data
                st.session_state.recommender = MovieRecommender(data)
                st.sidebar.success("Sample dataset loaded successfully!")
            else:
                st.sidebar.error("Failed to load sample dataset. Please try uploading your own.")
else:
    uploaded_file = st.sidebar.file_uploader("Upload a CSV file", type=["csv"])
    
    if uploaded_file is not None:
        try:
            with st.spinner("Loading your dataset..."):
                data = pd.read_csv(uploaded_file)
                required_columns = ['title', 'genres']
                
                if all(col in data.columns for col in required_columns):
                    st.session_state.dataset = data
                    st.session_state.recommender = MovieRecommender(data)
                    st.sidebar.success("Dataset loaded successfully!")
                else:
                    st.sidebar.error(f"CSV must contain at least these columns: {', '.join(required_columns)}")
        except Exception as e:
            st.sidebar.error(f"Error loading dataset: {str(e)}")

# If data is loaded, display recommendation interface
if st.session_state.dataset is not None and st.session_state.recommender is not None:
    
    # Main content
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Select a Movie")
        
        # Get list of movies for selection
        movie_df = st.session_state.dataset
        
        # Add search functionality
        search_term = st.text_input("🔍 Search for a movie by title, actor, director, or genre:", "")
        
        # Apply search filter if search term is provided
        if search_term and len(search_term) > 2:
            search_term = search_term.lower()
            
            # Create combined search mask across multiple columns
            title_mask = movie_df['title'].str.lower().str.contains(search_term, na=False)
            
            # Initialize masks for optional columns
            genre_mask = pd.Series([False] * len(movie_df))
            actor_mask = pd.Series([False] * len(movie_df))
            director_mask = pd.Series([False] * len(movie_df))
            overview_mask = pd.Series([False] * len(movie_df))
            
            # Add masks for columns that exist
            if 'genres' in movie_df.columns:
                genre_mask = movie_df['genres'].str.lower().str.contains(search_term, na=False)
                
            if 'actors' in movie_df.columns:
                actor_mask = movie_df['actors'].str.lower().str.contains(search_term, na=False)
                
            if 'director' in movie_df.columns:
                director_mask = movie_df['director'].str.lower().str.contains(search_term, na=False)
                
            if 'overview' in movie_df.columns:
                overview_mask = movie_df['overview'].str.lower().str.contains(search_term, na=False)
            
            # Combine all masks with OR operator
            combined_mask = title_mask | genre_mask | actor_mask | director_mask | overview_mask
            movie_df = movie_df[combined_mask]
            
            # Show search results count
            result_count = len(movie_df)
            if result_count > 0:
                st.success(f"Found {result_count} movies matching '{search_term}'")
            else:
                st.warning(f"No movies found matching '{search_term}'. Try a different search term.")
        
        # Filter for Bollywood movies if the checkbox is checked
        if data_option == "Use Sample Dataset" and st.session_state.show_bollywood:
            # Add a label to indicate we're filtering for Bollywood movies
            st.markdown("**🇮🇳 Showing Bollywood Movies 🇮🇳**")
            
            # Filter for known Bollywood actors or directors
            bollywood_actors = [
                "Shah Rukh Khan", "Kajol", "Aamir Khan", "Salman Khan", "Hrithik Roshan", 
                "Deepika Padukone", "Ranveer Singh", "Amitabh Bachchan", "Kareena Kapoor",
                "Ranbir Kapoor", "Priyanka Chopra", "Akshay Kumar", "Madhavan", "Karan Johar"
            ]
            
            # Look for Bollywood movies by checking if actors contain any of the names
            if 'actors' in movie_df.columns:
                bollywood_filter = movie_df['actors'].fillna('').apply(
                    lambda x: any(actor in x for actor in bollywood_actors)
                )
                movie_df = movie_df[bollywood_filter]
            # If no actors column, try to filter based on titles of known Bollywood movies
            else:
                bollywood_titles = [
                    "Dilwale Dulhania Le Jayenge", "3 Idiots", "Lagaan", "PK", "Dangal",
                    "Bajrangi Bhaijaan", "Queen", "Kabhi Khushi Kabhie Gham", 
                    "Zindagi Na Milegi Dobara", "Andhadhun", "Dil Chahta Hai", 
                    "Rang De Basanti", "Gully Boy", "Taare Zameen Par", "Bahubali",
                    "Sholay", "Mughal-E-Azam", "Mother India", "Pather Panchali",
                    "Guide", "Pyaasa", "Satya", "Black", "Gangs of Wasseypur",
                    "Swades", "Barfi!", "The Lunchbox", "Devdas", "Omkara", "Haider"
                ]
                movie_df = movie_df[movie_df['title'].isin(bollywood_titles)]
        
        # Add option to filter by genre
        if 'genres' in movie_df.columns:
            all_genres = []
            for genres in movie_df['genres'].dropna():
                for genre in genres.split(','):
                    all_genres.append(genre.strip())
            
            unique_genres = sorted(list(set(all_genres)))
            if unique_genres:
                selected_genre = st.selectbox("Filter by genre:", ["All Genres"] + unique_genres)
                if selected_genre != "All Genres":
                    movie_df = movie_df[movie_df['genres'].str.contains(selected_genre, case=False, na=False)]
        
        # Sort movies for selection
        movie_list = movie_df['title'].sort_values().tolist()
        
        if len(movie_list) == 0:
            st.error("No movies found with the current filter settings.")
            selected_movie = None
        else:
            selected_movie = st.selectbox("Choose a movie you like:", movie_list)
        
        num_recommendations = st.slider(
            "Number of recommendations:", 
            min_value=1, 
            max_value=20, 
            value=5
        )
        
        if selected_movie is not None:
            if st.button("Get Recommendations"):
                with st.spinner("Finding similar movies..."):
                    recommendations = st.session_state.recommender.recommend(
                        movie_title=selected_movie, 
                        n_recommendations=num_recommendations
                    )
                    st.session_state.recommendations = recommendations
        else:
            st.button("Get Recommendations", disabled=True)
            st.warning("Please select a movie first.")
    
    with col2:
        if st.session_state.recommendations is not None:
            st.subheader("Recommended Movies")
            
            recommendations = st.session_state.recommendations
            
            # Create tab layout
            tab1, tab2, tab3 = st.tabs(["Recommendations", "Visualization", "My Favorites"])
            
            with tab1:
                for i, (title, score) in enumerate(recommendations, 1):
                    # Create columns for movie info and favorite button
                    col_info, col_btn = st.columns([9, 1])
                    
                    # Create an expander for each movie
                    with col_info.expander(f"{i}. {title} (Similarity: {score:.2f})"):
                        movie_info = st.session_state.dataset[st.session_state.dataset['title'] == title]
                        
                        # Check if the movie exists in the dataset and has required columns
                        if not movie_info.empty:
                            if 'genres' in movie_info.columns:
                                st.write(f"**Genres:** {movie_info['genres'].iloc[0]}")
                            
                            # Display other available information
                            for col in ['director', 'actors', 'plot', 'keywords', 'overview']:
                                if col in movie_info.columns and pd.notna(movie_info[col].iloc[0]):
                                    st.write(f"**{col.capitalize()}:** {movie_info[col].iloc[0]}")
                    
                    # Favorite button
                    if title in st.session_state.favorites:
                        if col_btn.button("❤️", key=f"unfav_{title}_{i}"):
                            st.session_state.favorites.remove(title)
                            st.rerun()
                    else:
                        if col_btn.button("🤍", key=f"fav_{title}_{i}"):
                            st.session_state.favorites.append(title)
                            st.rerun()
            
            with tab2:
                if len(recommendations) > 0:
                    # Create a bar chart of similarity scores
                    titles, scores = zip(*recommendations)
                    
                    # Use Plotly for interactive visualization
                    fig = px.bar(
                        x=scores, 
                        y=titles, 
                        orientation='h',
                        labels={'x': 'Similarity Score', 'y': 'Movie Title'},
                        title=f"Movies Similar to '{selected_movie}'",
                        color=scores,
                        color_continuous_scale='Viridis',
                    )
                    fig.update_layout(yaxis={'categoryorder': 'total ascending'})
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Show explanation
                    with st.expander("How do these recommendations work?"):
                        st.markdown("""
                        ### Content-Based Filtering Explanation
                        
                        This recommendation system uses **content-based filtering** to suggest movies similar to your selection:
                        
                        1. **Feature Extraction**: The system extracts key features from movies like genres, directors, actors, and plot keywords.
                        
                        2. **Text Vectorization**: Text features are converted to numerical vectors using TF-IDF (Term Frequency-Inverse Document Frequency).
                        
                        3. **Similarity Calculation**: Cosine similarity measures how similar each movie is to your selected movie.
                        
                        4. **Ranking**: Movies are ranked by similarity score, with higher scores indicating greater similarity.
                        
                        The bar chart above shows the top recommendations sorted by similarity score (higher is more similar).
                        """)
            
            with tab3:
                if len(st.session_state.favorites) > 0:
                    st.markdown("### Your Favorite Movies")
                    st.markdown("Here are the movies you've saved as favorites. Click on a movie to see more details.")
                    
                    for i, title in enumerate(st.session_state.favorites, 1):
                        col_fav_info, col_fav_btn = st.columns([9, 1])
                        
                        with col_fav_info.expander(f"{i}. {title}"):
                            movie_info = st.session_state.dataset[st.session_state.dataset['title'] == title]
                            
                            # Check if the movie exists in the dataset and has required columns
                            if not movie_info.empty:
                                if 'genres' in movie_info.columns:
                                    st.write(f"**Genres:** {movie_info['genres'].iloc[0]}")
                                
                                # Display other available information
                                for col in ['director', 'actors', 'plot', 'keywords', 'overview']:
                                    if col in movie_info.columns and pd.notna(movie_info[col].iloc[0]):
                                        st.write(f"**{col.capitalize()}:** {movie_info[col].iloc[0]}")
                                
                                # Add button to get recommendations for this favorite movie
                                if st.button("Get Recommendations for This Movie", key=f"rec_fav_{i}"):
                                    with st.spinner(f"Finding movies similar to {title}..."):
                                        recommendations = st.session_state.recommender.recommend(
                                            movie_title=title, 
                                            n_recommendations=5
                                        )
                                        st.session_state.recommendations = recommendations
                                    st.rerun()
                        
                        # Remove from favorites button
                        if col_fav_btn.button("❌", key=f"remove_fav_{i}"):
                            st.session_state.favorites.remove(title)
                            st.rerun()
                else:
                    st.info("You haven't added any favorites yet. Click the heart icon (🤍) next to a movie to add it to your favorites.")
                    

else:
    # Display instructions for using the system
    st.markdown("### Welcome to the Movie Recommendation System")
    st.markdown("""
    To get started, please select an option from the sidebar:
    
    1. **Use Sample Dataset** - Use our pre-built collection of movies
    2. **Upload Your Own Dataset** - Use your own CSV file with movie data
    """)
    
    # Initialize favorites if not already done
    if 'favorites' not in st.session_state:
        st.session_state.favorites = []
    
    # Show example of expected data format
    with st.expander("Expected Data Format"):
        st.markdown("""
        Your CSV file should contain at least the following columns:
        - `title`: The title of the movie
        - `genres`: The genres of the movie (comma-separated)
        
        Optional but recommended columns:
        - `director`: The director of the movie
        - `actors`: Main actors (comma-separated)
        - `plot` or `overview`: A description of the movie
        - `keywords`: Keywords related to the movie (comma-separated)
        """)
        
        # Show example data
        example_data = pd.DataFrame({
            'title': ['The Shawshank Redemption', 'The Godfather', 'Pulp Fiction'],
            'genres': ['Drama', 'Crime, Drama', 'Crime, Drama'],
            'director': ['Frank Darabont', 'Francis Ford Coppola', 'Quentin Tarantino'],
            'actors': ['Tim Robbins, Morgan Freeman', 'Marlon Brando, Al Pacino', 'John Travolta, Uma Thurman']
        })
        
        st.dataframe(example_data)

# Footer
st.markdown("---")
st.markdown("Movie Recommendation System using Content-Based Filtering & Cosine Similarity")
