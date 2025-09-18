import pandas as pd

def create_simplified_dataset():
    """
    Create a simplified dataset with 53 movies from different categories.
    All arrays are guaranteed to have the same length.
    
    Returns:
        pd.DataFrame: A DataFrame with movie data including titles, genres, etc.
    """
    data = {
        'movieId': list(range(1, 54)),
        'title': [
            # Hollywood movies (20)
            "The Shawshank Redemption", "The Godfather", "The Dark Knight", 
            "Pulp Fiction", "Fight Club", "Forrest Gump", "Inception",
            "The Matrix", "Goodfellas", "The Silence of the Lambs",
            "Star Wars: Episode IV - A New Hope", "The Lord of the Rings: The Fellowship of the Ring",
            "Interstellar", "The Green Mile", "Gladiator", "The Departed",
            "The Prestige", "Alien", "Django Unchained", "The Lion King",
            
            # Bollywood movies (15)
            "Dilwale Dulhania Le Jayenge", "3 Idiots", "Lagaan", 
            "PK", "Dangal", "Bajrangi Bhaijaan", "Queen",
            "Kabhi Khushi Kabhie Gham", "Andhadhun", "Dil Chahta Hai", 
            "Rang De Basanti", "Gully Boy", "Taare Zameen Par", 
            "Bahubali: The Beginning", "Sholay",
            
            # International films (15)
            "Parasite", "Pan's Labyrinth", "Seven Samurai", "Spirited Away",
            "Life is Beautiful", "City of God", "Amélie", "Cinema Paradiso",
            "Oldboy", "Y Tu Mamá También", "Crouching Tiger, Hidden Dragon",
            "The Lives of Others", "The Seventh Seal", "Rashomon", "A Separation",
            
            # User requested movies (3)
            "The Diplomat", "Kesari 2", "Jaat"
        ],
        'genres': [
            # Hollywood genres (20)
            "Drama", "Crime, Drama", "Action, Crime, Drama", "Crime, Drama", "Drama", 
            "Drama, Romance", "Action, Adventure, Sci-Fi", "Action, Sci-Fi", "Biography, Crime, Drama",
            "Crime, Drama, Thriller", "Action, Adventure, Fantasy", "Adventure, Drama, Fantasy",
            "Adventure, Drama, Sci-Fi", "Crime, Drama, Fantasy", "Action, Adventure, Drama",
            "Crime, Drama, Thriller", "Drama, Mystery, Sci-Fi", "Horror, Sci-Fi", 
            "Drama, Western", "Animation, Adventure, Drama",
            
            # Bollywood genres (15)
            "Romance, Drama", "Comedy, Drama", "Drama, Sports, History", 
            "Comedy, Drama, Fantasy", "Biography, Drama, Sport", "Comedy, Drama, Adventure", "Comedy, Drama",
            "Drama, Family, Musical", "Crime, Drama, Mystery", "Comedy, Drama, Romance",
            "Drama, History", "Drama, Musical", "Drama, Family", 
            "Action, Drama, Fantasy", "Action, Adventure, Comedy",
            
            # International genres (15)
            "Comedy, Drama, Thriller", "Drama, Fantasy, War", "Action, Drama", "Animation, Adventure, Fantasy",
            "Comedy, Drama, Romance", "Crime, Drama", "Comedy, Romance", "Drama",
            "Action, Drama, Mystery", "Drama, Romance", "Action, Adventure, Fantasy",
            "Drama, Thriller", "Drama, Fantasy", "Crime, Drama, Mystery", "Drama, Mystery",
            
            # User requested movies genres (3)
            "Drama, Thriller, Political", "Action, Drama, Historical", "Drama, Action, Romance"
        ],
        'director': [
            # Hollywood directors (20)
            "Frank Darabont", "Francis Ford Coppola", "Christopher Nolan", 
            "Quentin Tarantino", "David Fincher", "Robert Zemeckis", "Christopher Nolan",
            "Lana & Lilly Wachowski", "Martin Scorsese", "Jonathan Demme",
            "George Lucas", "Peter Jackson", "Christopher Nolan", 
            "Frank Darabont", "Ridley Scott", "Martin Scorsese",
            "Christopher Nolan", "Ridley Scott", "Quentin Tarantino", "Roger Allers, Rob Minkoff",
            
            # Bollywood directors (15)
            "Aditya Chopra", "Rajkumar Hirani", "Ashutosh Gowariker", 
            "Rajkumar Hirani", "Nitesh Tiwari", "Kabir Khan", "Vikas Bahl",
            "Karan Johar", "Sriram Raghavan", "Farhan Akhtar", 
            "Rakeysh Omprakash Mehra", "Zoya Akhtar", "Aamir Khan", 
            "S. S. Rajamouli", "Ramesh Sippy",
            
            # International directors (15)
            "Bong Joon-ho", "Guillermo del Toro", "Akira Kurosawa", "Hayao Miyazaki",
            "Roberto Benigni", "Fernando Meirelles", "Jean-Pierre Jeunet", "Giuseppe Tornatore",
            "Park Chan-wook", "Alfonso Cuarón", "Ang Lee",
            "Florian Henckel von Donnersmarck", "Ingmar Bergman", "Akira Kurosawa", "Asghar Farhadi",
            
            # User requested movies directors (3)
            "Debora Cahn", "Anurag Singh", "Sanjay Sharma"
        ],
        'actors': [
            # Hollywood actors (20)
            "Tim Robbins, Morgan Freeman", "Marlon Brando, Al Pacino", "Christian Bale, Heath Ledger", 
            "John Travolta, Uma Thurman", "Brad Pitt, Edward Norton", "Tom Hanks, Robin Wright", "Leonardo DiCaprio, Joseph Gordon-Levitt",
            "Keanu Reeves, Laurence Fishburne", "Robert De Niro, Ray Liotta", "Anthony Hopkins, Jodie Foster",
            "Mark Hamill, Harrison Ford", "Elijah Wood, Ian McKellen", "Matthew McConaughey, Anne Hathaway", 
            "Tom Hanks, Michael Clarke Duncan", "Russell Crowe, Joaquin Phoenix", "Leonardo DiCaprio, Matt Damon",
            "Hugh Jackman, Christian Bale", "Sigourney Weaver, Tom Skerritt", "Jamie Foxx, Christoph Waltz", "Matthew Broderick, James Earl Jones",
            
            # Bollywood actors (15)
            "Shah Rukh Khan, Kajol", "Aamir Khan, R. Madhavan", "Aamir Khan, Gracy Singh", 
            "Aamir Khan, Anushka Sharma", "Aamir Khan, Fatima Sana Shaikh", "Salman Khan, Kareena Kapoor", "Kangana Ranaut, Rajkummar Rao",
            "Shah Rukh Khan, Kajol, Amitabh Bachchan", "Ayushmann Khurrana, Tabu", "Aamir Khan, Saif Ali Khan", 
            "Aamir Khan, Siddharth", "Ranveer Singh, Alia Bhatt", "Aamir Khan, Darsheel Safary", 
            "Prabhas, Rana Daggubati", "Dharmendra, Amitabh Bachchan",
            
            # International actors (15)
            "Song Kang-ho, Lee Sun-kyun", "Ivana Baquero, Sergi López", "Toshiro Mifune, Takashi Shimura", "Rumi Hiiragi, Miyu Irino",
            "Roberto Benigni, Nicoletta Braschi", "Alexandre Rodrigues, Leandro Firmino", "Audrey Tautou, Mathieu Kassovitz", "Salvatore Cascio, Philippe Noiret",
            "Choi Min-sik, Yoo Ji-tae", "Maribel Verdú, Gael García Bernal", "Chow Yun-fat, Michelle Yeoh",
            "Sebastian Koch, Martina Gedeck", "Max von Sydow, Gunnar Björnstrand", "Toshiro Mifune, Machiko Kyō", "Peyman Moaadi, Leila Hatami",
            
            # User requested movies actors (3)
            "Keri Russell, Rufus Sewell", "Akshay Kumar, Parineeti Chopra", "Sunny Deol, Sridevi"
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
            
            # Bollywood overviews (15)
            "A young woman goes to India to meet her fiancé's family but falls in love with another man who shows her the true meaning of love.",
            "Two friends embark on a quest for a lost buddy, their college days' third musketeer, which takes them on a journey of self-discovery.",
            "The people of a small village in Victorian India stake their future on a game of cricket against their ruthless British rulers.",
            "An alien comes to Earth on a research mission and befriends a TV journalist who helps him on his journey back home.",
            "The story of Mahavir Singh Phogat, a former wrestler who trains his daughters to become India's first world-class female wrestlers.",
            "A young mute girl from Pakistan gets lost in India and meets a man who helps her return home to her family.",
            "A Delhi girl from a traditional family sets out on a solo honeymoon after her marriage gets canceled.",
            "A family drama about an Indian family's strong bonds despite living abroad and the challenges they face.",
            "A series of mysterious events change the life of a blind pianist, who must now report a crime that he should technically know nothing of.",
            "Three young men learn to overcome barriers of tradition and class in modern Mumbai while pursuing their dreams.",
            "A group of young Indian men who become revolutionaries fighting for their country's independence.",
            "A coming-of-age story about an aspiring street rapper from the slums of Mumbai.",
            "A teacher helps a young boy with dyslexia overcome his disability and pursue his dreams.",
            "In ancient India, an adventurer embarks on a journey to find a mysterious place named Shivudu after a troubled childhood.",
            "A retired police officer's daughter is abducted, and he sets out to find her on his own.",
            
            # International overviews (15)
            "Greed and class discrimination threaten the newly formed symbiotic relationship between the wealthy Park family and the destitute Kim clan.",
            "In the aftermath of the Spanish Civil War, a young girl encounters a mythical faun who claims she is a princess from the underworld.",
            "A poor village hires seven masterless samurai to protect them from bandits in feudal Japan.",
            "A young girl enters a mysterious world ruled by gods, witches, and spirits where humans are changed into beasts.",
            "When an open-minded Jewish waiter and his son become victims of the Holocaust, he uses humor to shield his son from the horror of a concentration camp.",
            "In the poverty-stricken favelas of Rio de Janeiro, two young men choose different paths when they become fascinated with the world of crime.",
            "Amélie is an innocent and naive girl who decides to help those around her and, along the way, discovers love.",
            "A filmmaker recalls his childhood when falling in love with the pictures at the cinema of his home village and forms a deep friendship with the cinema's projectionist.",
            "After being kidnapped and imprisoned for fifteen years, Oh Dae-Su is released, only to find that he must find his captor in five days.",
            "In Mexico, two teenage boys and an attractive older woman embark on a road trip and learn a thing or two about life, friendship, sex, and each other.",
            "A young Chinese warrior steals a sword from a famed swordsman and then escapes into a world of romantic adventure with a mysterious man in the frontier of the nation.",
            "The lives of others are observed by a member of the secret police in East Germany who becomes absorbed by his subjects.",
            "A knight returning to Sweden after the Crusades seeks answers about life, death, and the existence of God as he plays chess against the Grim Reaper.",
            "A heinous crime and its aftermath are recalled from differing points of view.",
            "A married couple are faced with a difficult decision - to improve the life of their child by moving to another country or to stay in Iran and look after a deteriorating parent who has Alzheimer's disease.",
            
            # User requested movies overviews (3)
            "A career diplomat lands in a high-profile job as the US Ambassador to the United Kingdom as an international crisis erupts, and faces complex challenges that test her skills in international relations.",
            "A sequel to the 2019 historical war film, depicting the heroic saga of Havildar Ishar Singh who leads 21 Sikh soldiers in a last stand against Afghan forces at the Battle of Saragarhi in 1897.",
            "A powerful drama about a young man from the Jaat community in rural India who faces societal pressures and family expectations while fighting for his own dreams and identity."
        ]
    }
    
    return pd.DataFrame(data)