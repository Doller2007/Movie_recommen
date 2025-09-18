# 🎬 Content-Based Movie Recommendation System

A content-based movie recommendation system that suggests similar movies based on features like genre, director, actors, and plot. This system uses cosine similarity to find movies that match your preferences.

## 📋 Features

- **Content-Based Filtering**: Recommendations based on movie metadata, not user ratings
- **Interactive UI**: Clean and intuitive Streamlit interface
- **Search Functionality**: Easily find movies by title, actor, director, or genre
- **Genre Filtering**: Filter movies by genre
- **Bollywood Filter**: Dedicated filter for Bollywood movies
- **Visualization**: Visual representation of similarity scores
- **Favorites List**: Save your favorite movies for quick access
- **Customizable**: Upload your own dataset or use the included sample data

## 🚀 Getting Started

### Prerequisites

To run this application, you need Python 3.7+ and the following packages:

```bash
- streamlit
- pandas
- numpy
- matplotlib
- plotly
- scikit-learn
```

### Installation

1. Clone this repository or download the source code
2. Install the required packages:

```bash
pip install streamlit pandas numpy matplotlib plotly scikit-learn
```

### Running the Application

From the project directory, run:

```bash
streamlit run app.py
```

This will start a local web server and open the application in your default web browser. If it doesn't open automatically, navigate to the URL shown in your terminal (typically http://localhost:8501).

## 🧪 Using the Application

1. **Select a Movie**: Choose a movie from the dropdown list or use the search bar to find a specific movie
2. **Set Preferences**: 
   - Adjust the number of recommendations
   - Filter by genre (optional)
   - Toggle Bollywood filter (optional)
3. **Get Recommendations**: Click the "Get Recommendations" button to see similar movies
4. **Explore Results**: View recommendations across three tabs:
   - **Recommendations**: Detailed list of recommended movies
   - **Visualization**: Bar chart showing similarity scores
   - **My Favorites**: List of movies you've saved

## 📊 Dataset

The application includes a carefully curated dataset of 53 movies from various categories:
- Hollywood classics and modern films
- Bollywood movies
- International cinema

Each movie entry includes:
- Title
- Genre(s)
- Director
- Actors
- Overview/plot summary

## 📁 Project Structure

```
├── app.py                    # Main application file
├── movie_recommender.py      # Recommendation engine
├── utils.py                  # Helper functions
├── simplified_dataset.py     # Movie dataset
├── web_scraper.py            # Web scraping utilities
└── .streamlit/               # Streamlit configuration
    └── config.toml           # Streamlit server settings
```

## 🔧 Customization

### Using Your Own Dataset

You can upload your own movie dataset through the app's interface. Your CSV file should contain at least:
- `title`: Movie titles
- `genres`: Movie genres (comma-separated)

Other recommended columns:
- `director`: Movie director(s)
- `actors`: Main cast (comma-separated)
- `overview` or `plot`: Plot summary

## 👨‍💻 Implementation Details

This system uses:
- **TF-IDF Vectorization**: To convert text features into numerical vectors
- **Cosine Similarity**: To measure similarity between movies
- **Pandas DataFrames**: For efficient data handling
- **Streamlit**: For the interactive web interface

## 📝 License

This project is open source and available for personal and educational use.

## 🙏 Acknowledgments

- Movie data compiled from various open datasets
- Built with Streamlit, a great tool for creating data apps