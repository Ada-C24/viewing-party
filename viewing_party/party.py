# ------------- WAVE 1 --------------------

def create_movie(title, genre, rating):
    if not title or not genre or not rating:
        return None
    movie_dict = {
        'title': title,
        'genre': genre,
        'rating': rating
    }
    return movie_dict

def add_to_watched(user_data, movie):
    user_data["watched"].append(movie)

    return user_data

def add_to_watchlist(user_data, movie):
    user_data["watchlist"].append(movie)

    return user_data

def watch_movie(user_data, title):

    for i in range(len(user_data["watchlist"])):
        movie = user_data["watchlist"][i]
        if title == movie["title"]:
            watched_movie = user_data["watchlist"].pop(i)
            user_data["watched"].append(watched_movie)
    return user_data


# ------------- WAVE 2 --------------------

def get_watched_avg_rating(user_data):
    if not user_data["watched"]:
        return 0.0
    
    total_rating = 0.0

    for movie in user_data["watched"]:
        total_rating += movie["rating"]
    average_rating = total_rating / len(user_data["watched"])

    return average_rating


def get_most_watched_genre(user_data):
    if not user_data["watched"]:
        return None
    
    
    popular_genres = {}
    most_popular = None
    max_count = 0

    for movie in user_data["watched"]:
        genre = movie["genre"]
        popular_genres[genre] = popular_genres.get(genre, 0) + 1

    for genre, count in popular_genres.items():
        if count > max_count:
            most_popular = genre
            max_count = count
    
    return most_popular



# ------------- WAVE 3 --------------------

def get_friend_watched(user_data, subscription_filter=False):
    '''
    makes dictionary of movie dictionaries with no duplicates
    parameter: user_data(dictionary)
    returns = dictionary of movie dictionaries with 'movie title' as key

    '''
    if not user_data["friends"]:
        return {}

    friends_watched = {}
    for friend in user_data["friends"]:
        for movie in friend["watched"]:
            if subscription_filter:
                if movie["host"] in user_data["subscriptions"]:
                    friends_watched[movie["title"]] = movie
            else:
                friends_watched[movie["title"]] = movie
    return friends_watched

def get_unique_watched(user_data):
    '''
    determines movies user has watched,
    friends have not

    parameter: user_data(dictionary)
    returns: list of movie dictionaries

    '''
    
    unique_watched = []
    friends_watched = get_friend_watched(user_data)
    for movie in user_data["watched"]:
        if movie["title"] not in friends_watched:
            unique_watched.append(movie)

    return unique_watched

def get_friends_unique_watched(user_data):
    '''
    determines movies friends have watched,
    user has not

    parameter: user_data(dictionary)
    returns: list of movie dictionaries
    '''

    friends_watched = get_friend_watched(user_data)
    for movie in user_data["watched"]:
        if movie["title"] in friends_watched:
            friends_watched.pop(movie["title"])

    return list(friends_watched.values())


# ------------- WAVE 4 --------------------

def get_available_recs(user_data):
    '''
    Determines list of recommended movies.
    -User has not watched movies
    -At least one friend has watched it
    - The "host" of the movie is a service that is in the user's `"subscriptions"`

    parameter: user_data(dictionary)

    steps:
    -find which movies friends have watched that user has not
    -check movie “host” is under user's “subscriptions”
    '''
    friends_watched = get_friend_watched(user_data, subscription_filter=True)
    for movie in user_data["watched"]:
        if movie["title"] in friends_watched:
            friends_watched.pop(movie["title"])
    
    return list(friends_watched.values())
    

# ------------- WAVE 5 --------------------

def get_new_rec_by_genre(user_data):
    '''
    Determines list of recommended movies based on genre.
    -User has not watched movies
    -At least one friend has watched it
    - Genre is user's most watched genre
    parameter: user_data(dictionary)
    return: list of movie
    '''
    recommendations = []

    favorite_genre = get_most_watched_genre(user_data)

    if not favorite_genre:
        return []
    
    friends_watched = get_friend_watched(user_data)

    for movie in user_data["watched"]:
        if movie["title"] in friends_watched:
            friends_watched.pop(movie["title"])

    for movie in friends_watched.values():
        if movie["genre"] == favorite_genre:
            recommendations.append(movie)
    
    return recommendations


def get_rec_from_favorites(user_data):
    '''
    Determines list of recommended movies based on user's favorites.
    - No friend has watched it
    - In user's favorites


    parameter: user_data(dictionary)
    return: list of movies
    '''
    if not user_data["favorites"]:
        return []
    
    fav_recs = []
    friends_watched = get_friend_watched(user_data)

    for movie in user_data["favorites"]:
        if movie["title"] not in friends_watched:
            fav_recs.append(movie)

    return fav_recs
