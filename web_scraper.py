import trafilatura
import re
import json

def get_website_text_content(url: str) -> str:
    """
    This function takes a url and returns the main text content of the website.
    The text content is extracted using trafilatura and easier to understand.
    
    Args:
        url (str): The URL of the website to scrape.
        
    Returns:
        str: The main text content of the website.
    """
    try:
        # Send a request to the website
        downloaded = trafilatura.fetch_url(url)
        text = trafilatura.extract(downloaded)
        return text
    except Exception as e:
        print(f"Error scraping website: {str(e)}")
        return None

def extract_movie_data_from_web(movie_title):
    """
    Search for a movie and extract data from web sources.
    
    Args:
        movie_title (str): The title of the movie to search for.
        
    Returns:
        dict: A dictionary containing movie information.
    """
    try:
        # Construct search query URL
        search_query = movie_title.replace(" ", "+") + "+movie+info"
        url = f"https://www.google.com/search?q={search_query}"
        
        # Get website content
        content = get_website_text_content(url)
        
        if not content:
            return None
        
        # Parse content for movie information
        movie_data = {}
        movie_data["title"] = movie_title
        
        # Extract year (pattern: (YYYY))
        year_match = re.search(r'\((\d{4})\)', content)
        if year_match:
            movie_data["release_year"] = year_match.group(1)
        
        # Extract director (typically preceded by "Directed by" or "Director:")
        director_match = re.search(r'Directed? by[:\s]+([^.\n]+)', content, re.IGNORECASE)
        if director_match:
            movie_data["director"] = director_match.group(1).strip()
        
        # Extract genres (typically in a list or separated by commas)
        genres_match = re.search(r'Genres?[:\s]+([^.\n]+)', content, re.IGNORECASE)
        if genres_match:
            movie_data["genres"] = genres_match.group(1).strip()
        
        # Extract cast (typically preceded by "Cast" or "Starring")
        cast_match = re.search(r'Cast[:\s]+([^.\n]+)', content, re.IGNORECASE) or \
                    re.search(r'Starring[:\s]+([^.\n]+)', content, re.IGNORECASE)
        if cast_match:
            movie_data["actors"] = cast_match.group(1).strip()
        
        # Extract overview/plot (typically a paragraph after "Plot" or "Synopsis")
        plot_match = re.search(r'Plot[:\s]+([^.\n]+[^.\n]+[^.\n]+)', content, re.IGNORECASE) or \
                    re.search(r'Synopsis[:\s]+([^.\n]+[^.\n]+[^.\n]+)', content, re.IGNORECASE)
        if plot_match:
            movie_data["overview"] = plot_match.group(1).strip()
        
        # Extract rating if available
        rating_match = re.search(r'Rating[:\s]+(\d+(\.\d+)?)/10', content, re.IGNORECASE) or \
                      re.search(r'(\d+(\.\d+)?)/10 stars', content, re.IGNORECASE)
        if rating_match:
            movie_data["rating"] = rating_match.group(1)
        
        return movie_data
    
    except Exception as e:
        print(f"Error extracting movie data from web: {str(e)}")
        return None