import pandas as pd
import numpy as np
import requests
from io import StringIO
from simplified_dataset import create_simplified_dataset

def load_sample_data():
    """
    Load a sample movie dataset for demonstration purposes.
    
    Returns:
        pd.DataFrame: A dataframe containing movie data
    """
    try:
        # Use the MovieLens small dataset (only public domain data)
        url = "https://raw.githubusercontent.com/jpatokal/openflights/master/data/movies.dat"
        
        # If the above URL fails, try this one from Kaggle (made public and accessible)
        backup_url = "https://raw.githubusercontent.com/rounakbanik/The-Movies-Dataset/master/movies_metadata.csv"
        
        try:
            # Try the first URL
            response = requests.get(url)
            response.raise_for_status()
            data = pd.read_csv(StringIO(response.text), sep="::", engine='python', 
                               names=['movieId', 'title', 'genres'], encoding='latin-1')
        except:
            # If that fails, try the backup URL
            response = requests.get(backup_url)
            response.raise_for_status()
            data = pd.read_csv(StringIO(response.text))
            
            # Select relevant columns
            if 'title' in data.columns and 'genres' in data.columns:
                data = data[['id', 'title', 'genres', 'overview']]
            else:
                # Create a minimal dataset with necessary columns
                data = create_simplified_dataset()
        
        return data
        
    except Exception as e:
        print(f"Error loading sample data: {str(e)}")
        # Create a fallback dataset with verified array lengths
        return create_simplified_dataset()

def create_fallback_dataset():
    """
    Create a comprehensive fallback dataset when online sources fail.
    WARNING: This function is now deprecated. Use create_simplified_dataset() from simplified_dataset.py instead.
    
    Returns:
        pd.DataFrame: A dataframe with movie data including Hollywood, Bollywood and International films
    """
    # For backwards compatibility, return the simplified dataset
    return create_simplified_dataset()
    # Create a dataset with a large collection of movies
    data = {
        'movieId': list(range(1, 201)),
        'title': [
            # Hollywood classics (25)
            "The Shawshank Redemption", "The Godfather", "The Dark Knight", 
            "Pulp Fiction", "Fight Club", "Forrest Gump", "Inception",
            "The Matrix", "Goodfellas", "The Silence of the Lambs",
            "Star Wars: Episode IV - A New Hope", "The Lord of the Rings: The Fellowship of the Ring",
            "Interstellar", "The Green Mile", "Gladiator", "The Departed",
            "The Prestige", "Alien", "Django Unchained", "The Lion King",
            "Casablanca", "Gone with the Wind", "Citizen Kane", "Vertigo", "Psycho",
            
            # Modern Hollywood (25)
            "Avengers: Endgame", "Avatar", "Titanic", "Jurassic Park", "The Dark Knight Rises",
            "Joker", "Spider-Man: No Way Home", "Black Panther", "The Avengers", "Deadpool",
            "The Hunger Games", "The Matrix Resurrections", "Mad Max: Fury Road", "La La Land", "The Martian",
            "Get Out", "Whiplash", "Gravity", "The Social Network", "The Revenant",
            "The Wolf of Wall Street", "Bohemian Rhapsody", "A Star Is Born", "Ford v Ferrari", "Dunkirk",
            
            # Sci-Fi and Fantasy (25)
            "Blade Runner", "E.T. the Extra-Terrestrial", "The Terminator", "Back to the Future", "Alien",
            "Star Wars: The Empire Strikes Back", "The Lord of the Rings: The Two Towers", "The Lord of the Rings: The Return of the King",
            "Harry Potter and the Philosopher's Stone", "Harry Potter and the Deathly Hallows – Part 2",
            "The Fifth Element", "Star Trek", "The Thing", "District 9", "Avatar",
            "Dune", "Arrival", "Edge of Tomorrow", "The Martian", "Interstellar",
            "Guardians of the Galaxy", "Ready Player One", "Minority Report", "The Day the Earth Stood Still", "Contact",
            
            # Bollywood Classics (25)
            "Dilwale Dulhania Le Jayenge", "3 Idiots", "Lagaan", 
            "PK", "Dangal", "Bajrangi Bhaijaan", "Queen",
            "Kabhi Khushi Kabhie Gham", "Zindagi Na Milegi Dobara", "Andhadhun",
            "Dil Chahta Hai", "Rang De Basanti", "Gully Boy", 
            "Taare Zameen Par", "Bahubali: The Beginning", "Sholay",
            "Mughal-E-Azam", "Devdas", "Swades", "Barfi!",
            "Mother India", "Pather Panchali", "Guide", "Pyaasa", "Black",
            
            # Modern Bollywood (25)
            "Bahubali 2: The Conclusion", "Padmaavat", "Sultan", "Secret Superstar", "Sanju",
            "Raazi", "Uri: The Surgical Strike", "War", "Kabir Singh", "Dream Girl",
            "Mission Mangal", "Super 30", "Stree", "Simmba", "Chhichhore",
            "Gully Boy", "Article 15", "The Sky Is Pink", "Good Newwz", "Tanhaji",
            "Ludo", "AK vs AK", "Gangubai Kathiawadi", "The Kashmir Files", "RRR",
            
            # International Films (25)
            "Parasite", "Pan's Labyrinth", "Seven Samurai", "Spirited Away",
            "Life is Beautiful", "City of God", "Amélie", "Cinema Paradiso",
            "Oldboy", "Y Tu Mamá También", "Crouching Tiger, Hidden Dragon", "Ran",
            "The Lives of Others", "The Seventh Seal", "Metropolis", "Rashomon",
            "The 400 Blows", "Breathless", "Tokyo Story", "The Battleship Potemkin",
            "The Bicycle Thief", "8½", "The Hunt", "Ida", "A Separation",
            
            # Animation (25)
            "Toy Story", "Spirited Away", "The Lion King", "Up", "Inside Out",
            "WALL-E", "Finding Nemo", "Coco", "Spider-Man: Into the Spider-Verse", "Zootopia",
            "The Incredibles", "How to Train Your Dragon", "Ratatouille", "Frozen", "Moana",
            "Princess Mononoke", "My Neighbor Totoro", "Akira", "Your Name", "Grave of the Fireflies",
            "Soul", "Shrek", "Kung Fu Panda", "Big Hero 6", "Howl's Moving Castle",
            
            # Horror and Thriller (25)
            "The Exorcist", "The Shining", "Jaws", "Alien", "The Thing",
            "Halloween", "The Silence of the Lambs", "Psycho", "Get Out", "The Conjuring",
            "A Quiet Place", "The Babadook", "It Follows", "Hereditary", "The Witch",
            "The Cabin in the Woods", "28 Days Later", "Let the Right One In", "The Descent", "Saw",
            "The Ring", "Train to Busan", "Drag Me to Hell", "The Blair Witch Project", "Midsommar"
        ],
        'genres': [
            # Hollywood classics (25)
            "Drama", "Crime, Drama", "Action, Crime, Drama", "Crime, Drama", "Drama", 
            "Drama, Romance", "Action, Adventure, Sci-Fi", "Action, Sci-Fi", "Biography, Crime, Drama",
            "Crime, Drama, Thriller", "Action, Adventure, Fantasy", "Adventure, Drama, Fantasy",
            "Adventure, Drama, Sci-Fi", "Crime, Drama, Fantasy", "Action, Adventure, Drama",
            "Crime, Drama, Thriller", "Drama, Mystery, Sci-Fi", "Horror, Sci-Fi", 
            "Drama, Western", "Animation, Adventure, Drama",
            "Romance, Drama", "Drama, Romance, War", "Drama", "Mystery, Romance, Thriller", "Horror, Mystery, Thriller",
            
            # Modern Hollywood (25)
            "Action, Adventure, Sci-Fi", "Action, Adventure, Fantasy", "Drama, Romance", "Adventure, Sci-Fi, Thriller", 
            "Action, Crime, Drama", "Crime, Drama, Thriller", "Action, Adventure, Fantasy", "Action, Adventure, Sci-Fi", 
            "Action, Adventure, Sci-Fi", "Action, Comedy, Adventure", "Action, Adventure, Sci-Fi", "Action, Sci-Fi", 
            "Action, Adventure, Sci-Fi", "Comedy, Drama, Musical", "Adventure, Drama, Sci-Fi", "Horror, Mystery, Thriller", 
            "Drama, Music", "Drama, Sci-Fi, Thriller", "Biography, Drama", "Action, Adventure, Drama", 
            "Biography, Comedy, Crime", "Biography, Drama, Music", "Drama, Music, Romance", "Biography, Drama, Sport", "Action, Drama, War",
            
            # Sci-Fi and Fantasy (25)
            "Sci-Fi, Thriller", "Adventure, Family, Sci-Fi", "Action, Sci-Fi", "Adventure, Comedy, Sci-Fi", "Horror, Sci-Fi",
            "Action, Adventure, Fantasy", "Adventure, Drama, Fantasy", "Adventure, Drama, Fantasy",
            "Adventure, Family, Fantasy", "Adventure, Family, Fantasy", "Action, Adventure, Sci-Fi", "Action, Adventure, Sci-Fi",
            "Horror, Mystery, Sci-Fi", "Action, Sci-Fi, Thriller", "Action, Adventure, Fantasy",
            "Adventure, Drama, Sci-Fi", "Drama, Mystery, Sci-Fi", "Action, Adventure, Sci-Fi", "Adventure, Drama, Sci-Fi", "Adventure, Drama, Sci-Fi",
            "Action, Adventure, Comedy", "Action, Adventure, Sci-Fi", "Action, Crime, Sci-Fi", "Drama, Sci-Fi", "Drama, Mystery, Sci-Fi",
            
            # Bollywood Classics (25)
            "Romance, Drama", "Comedy, Drama", "Drama, Sports, History", 
            "Comedy, Drama, Fantasy", "Biography, Drama, Sport", "Comedy, Drama, Adventure", "Comedy, Drama",
            "Drama, Family, Musical", "Adventure, Comedy, Drama", "Crime, Drama, Mystery",
            "Comedy, Drama, Romance", "Drama, History", "Drama, Musical", 
            "Drama, Family", "Action, Drama, Fantasy", "Action, Adventure, Comedy",
            "Drama, History, Romance", "Drama, Musical, Romance", "Drama, Romance", "Comedy, Drama, Romance",
            "Drama, Family", "Drama", "Drama, Musical, Romance", "Drama, Musical, Romance", "Drama",
            
            # Modern Bollywood (25)
            "Action, Drama, Fantasy", "Drama, History, Romance", "Action, Drama, Romance", "Drama, Music", "Biography, Comedy, Drama",
            "Action, Drama, Thriller", "Action, Drama, War", "Action, Thriller", "Romance, Drama", "Comedy, Romance",
            "Drama, Sci-Fi", "Biography, Drama", "Comedy, Horror", "Action, Comedy", "Comedy, Drama",
            "Drama, Musical", "Crime, Drama", "Drama, Romance", "Comedy, Drama", "Action, Adventure, History",
            "Comedy, Crime, Drama", "Comedy, Drama, Thriller", "Biography, Crime, Drama", "Drama, History", "Action, Drama, Fantasy",
            
            # International Films (25)
            "Comedy, Drama, Thriller", "Drama, Fantasy, War", "Action, Drama", "Animation, Adventure, Fantasy",
            "Comedy, Drama, Romance", "Crime, Drama", "Comedy, Romance", "Drama",
            "Action, Drama, Mystery", "Drama, Romance", "Action, Adventure, Fantasy", "Action, Drama, War",
            "Drama, Thriller", "Drama, Fantasy", "Drama, Sci-Fi", "Crime, Drama, Mystery",
            "Drama", "Drama, Romance", "Drama", "Drama, History, War",
            "Drama", "Comedy, Drama", "Drama, Thriller", "Drama", "Drama, Mystery",
            
            # Animation (25)
            "Adventure, Animation, Comedy", "Animation, Adventure, Family", "Animation, Adventure, Drama", 
            "Animation, Adventure, Comedy", "Animation, Adventure, Comedy", "Animation, Adventure, Family", 
            "Animation, Adventure, Comedy", "Animation, Adventure, Family", "Animation, Action, Adventure", 
            "Animation, Adventure, Comedy", "Animation, Action, Adventure", "Animation, Action, Adventure", 
            "Animation, Adventure, Comedy", "Animation, Adventure, Comedy", "Animation, Adventure, Comedy",
            "Animation, Adventure, Fantasy", "Animation, Adventure, Family", "Animation, Action, Sci-Fi", 
            "Animation, Drama, Fantasy", "Animation, Drama, War", "Animation, Adventure, Comedy", 
            "Animation, Adventure, Comedy", "Animation, Action, Comedy", "Animation, Action, Adventure", 
            "Animation, Adventure, Family",
            
            # Horror and Thriller (25)
            "Horror", "Horror, Thriller", "Adventure, Horror, Thriller", "Horror, Sci-Fi", "Horror, Mystery, Sci-Fi",
            "Horror, Thriller", "Crime, Drama, Thriller", "Horror, Mystery, Thriller", "Horror, Mystery, Thriller", "Horror, Mystery, Thriller",
            "Drama, Horror, Sci-Fi", "Horror, Mystery, Thriller", "Horror, Mystery, Thriller", "Horror, Mystery, Thriller", "Horror, Mystery",
            "Comedy, Horror", "Horror, Sci-Fi", "Horror, Mystery, Romance", "Adventure, Horror", "Crime, Horror, Mystery",
            "Horror, Mystery", "Action, Horror, Thriller", "Comedy, Horror", "Horror, Mystery", "Drama, Horror, Mystery"
        ],
        'overview': [
            # Hollywood overviews (20)
            "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.",
            "The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his reluctant son.",
            "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests of his ability to fight injustice.",
            "The lives of two mob hitmen, a boxer, a gangster and his wife, and a pair of diner bandits intertwine in four tales of violence and redemption.",
            "An insomniac office worker and a devil-may-care soapmaker form an underground fight club that evolves into something much, much more.",
            "The presidencies of Kennedy and Johnson, the events of Vietnam, Watergate, and other history unfold through the perspective of an Alabama man with an IQ of 75.",
            "A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.",
            "A computer hacker learns from mysterious rebels about the true nature of his reality and his role in the war against its controllers.",
            "The story of Henry Hill and his life in the mob, covering his relationship with his wife Karen Hill and his mob partners Jimmy Conway and Tommy DeVito.",
            "A young F.B.I. cadet must receive the help of an incarcerated and manipulative cannibal killer to help catch another serial killer.",
            "Luke Skywalker joins forces with a Jedi Knight, a cocky pilot, a Wookiee and two droids to save the galaxy from the Empire's world-destroying battle station.",
            "A meek Hobbit from the Shire and eight companions set out on a journey to destroy the powerful One Ring and save Middle-earth from the Dark Lord Sauron.",
            "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
            "The lives of guards on Death Row are affected by one of their charges: a black man accused of child murder and rape, yet who has a mysterious gift.",
            "A former Roman General sets out to exact vengeance against the corrupt emperor who murdered his family and sent him into slavery.",
            "An undercover cop and a mole in the police attempt to identify each other while infiltrating an Irish gang in South Boston.",
            "After a tragic accident, two stage magicians engage in a battle to create the ultimate illusion while sacrificing everything they have to outwit each other.",
            "After a space merchant vessel receives an unknown transmission as a distress call, one of the crew is attacked by a mysterious life form.",
            "With the help of a German bounty hunter, a freed slave sets out to rescue his wife from a brutal Mississippi plantation owner.",
            "Lion prince Simba and his father are targeted by his bitter uncle, who wants to ascend the throne himself.",
            # Bollywood overviews (20)
            "A young woman goes to India to meet her fiancé's family but falls in love with another man who shows her the true meaning of love.",
            "Two friends embark on a quest for a lost buddy, their college days' third musketeer, which takes them on a journey of self-discovery.",
            "The people of a small village in Victorian India stake their future on a game of cricket against their ruthless British rulers.",
            "An alien comes to Earth on a research mission and befriends a TV journalist who helps him on his journey back home.",
            "The story of Mahavir Singh Phogat, a former wrestler who trains his daughters to become India's first world-class female wrestlers.",
            "A young mute girl from Pakistan gets lost in India and meets a man who helps her return home to her family.",
            "A Delhi girl from a traditional family sets out on a solo honeymoon after her marriage gets canceled.",
            "A family drama about an Indian family's strong bonds despite living abroad and the challenges they face.",
            "Three friends decide to turn their fantasy vacation into reality after one of their number becomes engaged.",
            "A series of mysterious events change the life of a blind pianist, who must now report a crime that he should technically know nothing of.",
            "Three young men learn to overcome barriers of tradition and class in modern Mumbai while pursuing their dreams.",
            "A group of young Indian men who become revolutionaries fighting for their country's independence.",
            "A coming-of-age story about an aspiring street rapper from the slums of Mumbai.",
            "A teacher helps a young boy with dyslexia overcome his disability and pursue his dreams.",
            "In ancient India, an adventurer embarks on a journey to find a mysterious place named Shivudu after a troubled childhood.",
            "A retired police officer's daughter is abducted, and he sets out to find her on his own.",
            "An epic historical drama about Emperor Akbar and his romance with courtesan Anarkali.",
            "A tragic love story between a wealthy businessman and a courtesan in early 1900s Calcutta.",
            "A NASA scientist returns to his village in India to take his nanny to America with him.",
            "A mute boy with autism develops a special bond with a barber with a tragic past.",
            # International overviews (10)
            "Greed and class discrimination threaten the newly formed symbiotic relationship between the wealthy Park family and the destitute Kim clan.",
            "In the aftermath of the Spanish Civil War, a young girl encounters a mythical faun who claims she is a princess from the underworld.",
            "A poor village hires seven masterless samurai to protect them from bandits in feudal Japan.",
            "A young girl enters a mysterious world ruled by gods, witches, and spirits where humans are changed into beasts.",
            "When an open-minded Jewish waiter and his son become victims of the Holocaust, he uses humor to shield his son from the horror of a concentration camp.",
            "In the poverty-stricken favelas of Rio de Janeiro, two young men choose different paths when they become fascinated with the world of crime.",
            "Amélie is an innocent and naive girl who decides to help those around her and, along the way, discovers love.",
            "A filmmaker recalls his childhood when falling in love with the pictures at the cinema of his home village and forms a deep friendship with the cinema's projectionist.",
            "After being kidnapped and imprisoned for fifteen years, Oh Dae-Su is released, only to find that he must find his captor in five days.",
            "In Mexico, two teenage boys and an attractive older woman embark on a road trip and learn a thing or two about life, friendship, sex, and each other."
        ],
        'director': [
            # Hollywood classics (25)
            "Frank Darabont", "Francis Ford Coppola", "Christopher Nolan", 
            "Quentin Tarantino", "David Fincher", "Robert Zemeckis", "Christopher Nolan",
            "Lana & Lilly Wachowski", "Martin Scorsese", "Jonathan Demme",
            "George Lucas", "Peter Jackson", "Christopher Nolan", 
            "Frank Darabont", "Ridley Scott", "Martin Scorsese",
            "Christopher Nolan", "Ridley Scott", "Quentin Tarantino", "Roger Allers, Rob Minkoff",
            "Michael Curtiz", "Victor Fleming", "Orson Welles", "Alfred Hitchcock", "Alfred Hitchcock",
            
            # Modern Hollywood (25)
            "Anthony & Joe Russo", "James Cameron", "James Cameron", "Steven Spielberg", "Christopher Nolan",
            "Todd Phillips", "Jon Watts", "Ryan Coogler", "Joss Whedon", "Tim Miller",
            "Gary Ross", "Lana Wachowski", "George Miller", "Damien Chazelle", "Ridley Scott",
            "Jordan Peele", "Damien Chazelle", "Alfonso Cuarón", "David Fincher", "Alejandro González Iñárritu",
            "Martin Scorsese", "Bryan Singer", "Bradley Cooper", "James Mangold", "Christopher Nolan",
            
            # Sci-Fi and Fantasy (25)
            "Ridley Scott", "Steven Spielberg", "James Cameron", "Robert Zemeckis", "Ridley Scott",
            "Irvin Kershner", "Peter Jackson", "Peter Jackson", "Chris Columbus", "David Yates",
            "Luc Besson", "J.J. Abrams", "John Carpenter", "Neill Blomkamp", "James Cameron",
            "Denis Villeneuve", "Denis Villeneuve", "Doug Liman", "Ridley Scott", "Christopher Nolan",
            "James Gunn", "Steven Spielberg", "Steven Spielberg", "Robert Wise", "Robert Zemeckis",
            
            # Bollywood Classics (25)
            "Aditya Chopra", "Rajkumar Hirani", "Ashutosh Gowariker", 
            "Rajkumar Hirani", "Nitesh Tiwari", "Kabir Khan", "Vikas Bahl",
            "Karan Johar", "Zoya Akhtar", "Sriram Raghavan",
            "Farhan Akhtar", "Rakeysh Omprakash Mehra", "Zoya Akhtar", 
            "Aamir Khan", "S. S. Rajamouli", "Ramesh Sippy",
            "K. Asif", "Sanjay Leela Bhansali", "Ashutosh Gowariker", "Anurag Basu",
            "Mehboob Khan", "Satyajit Ray", "Vijay Anand", "Guru Dutt", "Sanjay Leela Bhansali",
            
            # Modern Bollywood (25)
            "S. S. Rajamouli", "Sanjay Leela Bhansali", "Ali Abbas Zafar", "Advait Chandan", "Rajkumar Hirani",
            "Meghna Gulzar", "Aditya Dhar", "Siddharth Anand", "Sandeep Reddy Vanga", "Raaj Shaandilyaa",
            "Jagan Shakti", "Vikas Bahl", "Amar Kaushik", "Rohit Shetty", "Nitesh Tiwari",
            "Zoya Akhtar", "Anubhav Sinha", "Shonali Bose", "Raj Mehta", "Om Raut",
            "Anurag Basu", "Vikramaditya Motwane", "Sanjay Leela Bhansali", "Vivek Agnihotri", "S. S. Rajamouli",
            
            # International Films (25)
            "Bong Joon-ho", "Guillermo del Toro", "Akira Kurosawa", "Hayao Miyazaki",
            "Roberto Benigni", "Fernando Meirelles", "Jean-Pierre Jeunet", "Giuseppe Tornatore",
            "Park Chan-wook", "Alfonso Cuarón", "Ang Lee", "Akira Kurosawa",
            "Florian Henckel von Donnersmarck", "Ingmar Bergman", "Fritz Lang", "Akira Kurosawa",
            "François Truffaut", "Jean-Luc Godard", "Yasujirō Ozu", "Sergei Eisenstein",
            "Vittorio De Sica", "Federico Fellini", "Thomas Vinterberg", "Paweł Pawlikowski", "Asghar Farhadi",
            
            # Animation (25)
            "John Lasseter", "Hayao Miyazaki", "Roger Allers, Rob Minkoff", "Pete Docter", "Pete Docter, Ronnie Del Carmen",
            "Andrew Stanton", "Andrew Stanton", "Lee Unkrich", "Peter Ramsey, Rodney Rothman, Bob Persichetti", "Byron Howard, Rich Moore",
            "Brad Bird", "Chris Sanders, Dean DeBlois", "Brad Bird", "Chris Buck, Jennifer Lee", "Ron Clements, John Musker",
            "Hayao Miyazaki", "Hayao Miyazaki", "Katsuhiro Otomo", "Makoto Shinkai", "Isao Takahata",
            "Pete Docter", "Andrew Adamson, Vicky Jenson", "Mark Osborne, John Stevenson", "Don Hall, Chris Williams", "Hayao Miyazaki",
            
            # Horror and Thriller (25)
            "William Friedkin", "Stanley Kubrick", "Steven Spielberg", "Ridley Scott", "John Carpenter",
            "John Carpenter", "Jonathan Demme", "Alfred Hitchcock", "Jordan Peele", "James Wan",
            "John Krasinski", "Jennifer Kent", "David Robert Mitchell", "Ari Aster", "Robert Eggers",
            "Drew Goddard", "Danny Boyle", "Tomas Alfredson", "Neil Marshall", "James Wan",
            "Gore Verbinski", "Yeon Sang-ho", "Sam Raimi", "Daniel Myrick, Eduardo Sánchez", "Ari Aster"
        ],
        'actors': [
            # Hollywood classics (25)
            "Tim Robbins, Morgan Freeman", "Marlon Brando, Al Pacino", "Christian Bale, Heath Ledger", 
            "John Travolta, Uma Thurman", "Brad Pitt, Edward Norton", "Tom Hanks, Robin Wright", "Leonardo DiCaprio, Joseph Gordon-Levitt",
            "Keanu Reeves, Laurence Fishburne", "Robert De Niro, Ray Liotta", "Anthony Hopkins, Jodie Foster",
            "Mark Hamill, Harrison Ford", "Elijah Wood, Ian McKellen", "Matthew McConaughey, Anne Hathaway", 
            "Tom Hanks, Michael Clarke Duncan", "Russell Crowe, Joaquin Phoenix", "Leonardo DiCaprio, Matt Damon",
            "Hugh Jackman, Christian Bale", "Sigourney Weaver, Tom Skerritt", "Jamie Foxx, Christoph Waltz", "Matthew Broderick, James Earl Jones",
            "Humphrey Bogart, Ingrid Bergman", "Clark Gable, Vivien Leigh", "Orson Welles, Joseph Cotten", "James Stewart, Kim Novak", "Anthony Perkins, Janet Leigh",
            
            # Modern Hollywood (25)
            "Robert Downey Jr., Chris Evans", "Sam Worthington, Zoe Saldana", "Leonardo DiCaprio, Kate Winslet", "Sam Neill, Laura Dern", "Christian Bale, Tom Hardy",
            "Joaquin Phoenix, Robert De Niro", "Tom Holland, Zendaya", "Chadwick Boseman, Michael B. Jordan", "Robert Downey Jr., Chris Evans", "Ryan Reynolds, Morena Baccarin",
            "Jennifer Lawrence, Josh Hutcherson", "Keanu Reeves, Carrie-Anne Moss", "Tom Hardy, Charlize Theron", "Ryan Gosling, Emma Stone", "Matt Damon, Jessica Chastain",
            "Daniel Kaluuya, Allison Williams", "Miles Teller, J.K. Simmons", "Sandra Bullock, George Clooney", "Jesse Eisenberg, Andrew Garfield", "Leonardo DiCaprio, Tom Hardy",
            "Leonardo DiCaprio, Jonah Hill", "Rami Malek, Lucy Boynton", "Bradley Cooper, Lady Gaga", "Matt Damon, Christian Bale", "Tom Hardy, Mark Rylance",
            
            # Sci-Fi and Fantasy (25)
            "Harrison Ford, Rutger Hauer", "Henry Thomas, Drew Barrymore", "Arnold Schwarzenegger, Linda Hamilton", "Michael J. Fox, Christopher Lloyd", "Sigourney Weaver, Tom Skerritt",
            "Mark Hamill, Harrison Ford", "Elijah Wood, Ian McKellen", "Elijah Wood, Viggo Mortensen", "Daniel Radcliffe, Rupert Grint", "Daniel Radcliffe, Emma Watson",
            "Bruce Willis, Milla Jovovich", "Chris Pine, Zachary Quinto", "Kurt Russell, Keith David", "Sharlto Copley, Jason Cope", "Sam Worthington, Zoe Saldana",
            "Timothée Chalamet, Rebecca Ferguson", "Amy Adams, Jeremy Renner", "Tom Cruise, Emily Blunt", "Matt Damon, Jessica Chastain", "Matthew McConaughey, Anne Hathaway",
            "Chris Pratt, Zoe Saldana", "Tye Sheridan, Olivia Cooke", "Tom Cruise, Colin Farrell", "Michael Rennie, Patricia Neal", "Jodie Foster, Matthew McConaughey",
            
            # Bollywood Classics (25)
            "Shah Rukh Khan, Kajol", "Aamir Khan, R. Madhavan", "Aamir Khan, Gracy Singh", 
            "Aamir Khan, Anushka Sharma", "Aamir Khan, Fatima Sana Shaikh", "Salman Khan, Kareena Kapoor", "Kangana Ranaut, Rajkummar Rao",
            "Shah Rukh Khan, Kajol, Amitabh Bachchan", "Hrithik Roshan, Farhan Akhtar", "Ayushmann Khurrana, Tabu",
            "Aamir Khan, Saif Ali Khan", "Aamir Khan, Siddharth", "Ranveer Singh, Alia Bhatt", 
            "Aamir Khan, Darsheel Safary", "Prabhas, Rana Daggubati", "Dharmendra, Amitabh Bachchan",
            "Prithviraj Kapoor, Dilip Kumar", "Shah Rukh Khan, Aishwarya Rai", "Shah Rukh Khan, Gayatri Joshi", "Ranbir Kapoor, Priyanka Chopra",
            "Nargis, Sunil Dutt", "Soumitra Chatterjee, Sharmila Tagore", "Dev Anand, Waheeda Rehman", "Guru Dutt, Mala Sinha", "Amitabh Bachchan, Rani Mukerji",
            
            # Modern Bollywood (25)
            "Prabhas, Anushka Shetty", "Ranveer Singh, Deepika Padukone", "Salman Khan, Anushka Sharma", "Zaira Wasim, Meher Vij", "Ranbir Kapoor, Vicky Kaushal",
            "Alia Bhatt, Vicky Kaushal", "Vicky Kaushal, Yami Gautam", "Hrithik Roshan, Tiger Shroff", "Shahid Kapoor, Kiara Advani", "Ayushmann Khurrana, Nushrat Bharucha",
            "Akshay Kumar, Vidya Balan", "Hrithik Roshan, Mrunal Thakur", "Shraddha Kapoor, Rajkummar Rao", "Ranveer Singh, Sara Ali Khan", "Sushant Singh Rajput, Shraddha Kapoor",
            "Ranveer Singh, Alia Bhatt", "Ayushmann Khurrana, Isha Talwar", "Priyanka Chopra, Farhan Akhtar", "Akshay Kumar, Kareena Kapoor", "Ajay Devgn, Saif Ali Khan",
            "Abhishek Bachchan, Rajkummar Rao", "Anil Kapoor, Anurag Kashyap", "Alia Bhatt, Ajay Devgn", "Anupam Kher, Mithun Chakraborty", "Ram Charan, Jr NTR",
            
            # International Films (25)
            "Song Kang-ho, Lee Sun-kyun", "Ivana Baquero, Sergi López", "Toshiro Mifune, Takashi Shimura", "Rumi Hiiragi, Miyu Irino",
            "Roberto Benigni, Nicoletta Braschi", "Alexandre Rodrigues, Leandro Firmino", "Audrey Tautou, Mathieu Kassovitz", "Salvatore Cascio, Philippe Noiret",
            "Choi Min-sik, Yoo Ji-tae", "Maribel Verdú, Gael García Bernal", "Chow Yun-fat, Michelle Yeoh", "Tatsuya Nakadai, Akira Terao",
            "Sebastian Koch, Martina Gedeck", "Max von Sydow, Gunnar Björnstrand", "Brigitte Helm, Gustav Fröhlich", "Toshiro Mifune, Machiko Kyō",
            "Jean-Pierre Léaud, Albert Rémy", "Jean-Paul Belmondo, Jean Seberg", "Chishū Ryū, Setsuko Hara", "Vladimir Barsky, Aleksandr Antonov",
            "Lamberto Maggiorani, Enzo Staiola", "Marcello Mastroianni, Anouk Aimée", "Mads Mikkelsen, Thomas Bo Larsen", "Agata Trzebuchowska, Agata Kulesza", "Peyman Moaadi, Leila Hatami",
            
            # Animation (25)
            "Tom Hanks, Tim Allen", "Rumi Hiiragi, Miyu Irino", "Matthew Broderick, Jeremy Irons", "Ed Asner, Jordan Nagai", "Amy Poehler, Phyllis Smith",
            "Ben Burtt, Elissa Knight", "Albert Brooks, Ellen DeGeneres", "Anthony Gonzalez, Gael García Bernal", "Shameik Moore, Jake Johnson", "Ginnifer Goodwin, Jason Bateman",
            "Craig T. Nelson, Holly Hunter", "Jay Baruchel, Gerard Butler", "Patton Oswalt, Lou Romano", "Kristen Bell, Idina Menzel", "Auli'i Cravalho, Dwayne Johnson",
            "Yōji Matsuda, Yuriko Ishida", "Noriko Hidaka, Chika Sakamoto", "Mitsuo Iwata, Nozomu Sasaki", "Ryunosuke Kamiki, Mone Kamishiraishi", "Tsutomu Tatsumi, Ayano Shiraishi",
            "Jamie Foxx, Tina Fey", "Mike Myers, Eddie Murphy", "Jack Black, Dustin Hoffman", "Scott Adsit, Ryan Potter", "Chieko Baisho, Takuya Kimura",
            
            # Horror and Thriller (25)
            "Ellen Burstyn, Max von Sydow", "Jack Nicholson, Shelley Duvall", "Roy Scheider, Robert Shaw", "Sigourney Weaver, Tom Skerritt", "Kurt Russell, Keith David",
            "Donald Pleasence, Jamie Lee Curtis", "Anthony Hopkins, Jodie Foster", "Anthony Perkins, Janet Leigh", "Daniel Kaluuya, Allison Williams", "Vera Farmiga, Patrick Wilson",
            "Emily Blunt, John Krasinski", "Essie Davis, Noah Wiseman", "Maika Monroe, Keir Gilchrist", "Toni Collette, Alex Wolff", "Anya Taylor-Joy, Ralph Ineson",
            "Kristen Connolly, Chris Hemsworth", "Cillian Murphy, Naomie Harris", "Kåre Hedebrant, Lina Leandersson", "Shauna Macdonald, Natalie Mendoza", "Cary Elwes, Danny Glover",
            "Naomi Watts, Martin Henderson", "Gong Yoo, Jung Yu-mi", "Alison Lohman, Justin Long", "Heather Donahue, Michael C. Williams", "Florence Pugh, Jack Reynor"
        ]
    }
    
    return pd.DataFrame(data)

def preprocess_data(data):
    """
    Preprocess the movie data for content-based recommendation.
    
    Args:
        data (pd.DataFrame): The raw movie data
        
    Returns:
        pd.DataFrame: Preprocessed movie data
    """
    # Create a copy of the data
    df = data.copy()
    
    # Make sure required columns exist
    if 'title' not in df.columns:
        raise ValueError("Dataset must contain a 'title' column")
    
    # Handle different dataset formats
    if 'genres' not in df.columns and 'genre' in df.columns:
        df['genres'] = df['genre']
    
    if 'genres' not in df.columns:
        df['genres'] = ""
    
    # Convert genre format if needed (some datasets store as JSON)
    if isinstance(df['genres'].iloc[0], str) and df['genres'].iloc[0].startswith('[{'):
        try:
            import ast
            import json
            
            def extract_genres(genre_json):
                try:
                    # Try to parse JSON
                    genres = json.loads(genre_json)
                    return ", ".join([g['name'] for g in genres])
                except:
                    try:
                        # Try to parse Python literal
                        genres = ast.literal_eval(genre_json)
                        return ", ".join([g['name'] for g in genres])
                    except:
                        return ""
            
            df['genres'] = df['genres'].apply(extract_genres)
        except:
            pass  # If conversion fails, keep as is
    
    # Fill missing values
    for col in df.columns:
        if df[col].dtype == object:  # Only fill text columns
            df[col] = df[col].fillna('')
    
    # Remove duplicates based on title
    df = df.drop_duplicates(subset=['title'])
    
    # Reset index
    df = df.reset_index(drop=True)
    
    return df

def extract_features(data):
    """
    Extract and combine relevant features for content-based recommendation.
    
    Args:
        data (pd.DataFrame): Preprocessed movie data
        
    Returns:
        list: A list of combined feature strings for each movie
    """
    features = []
    
    for _, row in data.iterrows():
        feature_list = []
        
        # Always include genres
        if 'genres' in data.columns:
            feature_list.append(row['genres'])
        
        # Add other available features with appropriate weighting
        if 'director' in data.columns:
            # Add director multiple times to increase weight
            directors = [row['director']] * 3  # Giving directors more weight
            feature_list.extend(directors)
        
        if 'actors' in data.columns:
            feature_list.append(row['actors'])
        
        if 'keywords' in data.columns:
            feature_list.append(row['keywords'])
        
        # Include plot information if available
        for plot_col in ['plot', 'overview', 'description']:
            if plot_col in data.columns:
                feature_list.append(row[plot_col])
                break
        
        # Combine all features into a single string
        combined_features = ' '.join(feature_list)
        features.append(combined_features)
    
    return features
