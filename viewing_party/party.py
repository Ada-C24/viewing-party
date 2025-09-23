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
    copy_user_data = user_data.copy()
    copy_user_data["watched"].append(movie)

    return copy_user_data

def add_to_watchlist(user_data, movie):
    copy_user_data = user_data.copy()
    copy_user_data["watchlist"].append(movie)

    return copy_user_data

def watch_movie(user_data, title):
    copy_user_data = user_data.copy()

    for i in range(len(copy_user_data["watchlist"])):
        movie = copy_user_data["watchlist"][i]
        if title == movie["title"]:
            watched_movie = copy_user_data["watchlist"].pop(i)
            copy_user_data["watched"].append(watched_movie)
    return copy_user_data


# ------------- WAVE 2 --------------------

def get_watched_avg_rating(user_data):
    if not user_data["watched"]:
        return 0.0
    
    copy_user_data = user_data.copy()
    total_rating = 0.0

    for movie in copy_user_data["watched"]:
        total_rating += movie["rating"]
    average_rating = total_rating / len(copy_user_data["watched"])

    return average_rating


def get_most_watched_genre(user_data):
    if not user_data["watched"]:
        return None
    
    copy_user_data = user_data.copy()
    popular_genres = {}
    most_popular = None
    max_count = 0

    for movie in copy_user_data["watched"]:
        genre = movie["genre"]
        popular_genres[genre] = popular_genres.get(genre, 0) + 1

    for genre, count in popular_genres.items():
        if count > max_count:
            most_popular = genre
            max_count = count
    
    return most_popular





# -----------------------------------------
# ------------- WAVE 3 --------------------
# -----------------------------------------
def get_friend_watched(user_data):
    '''
    makes dictionary of movie dictionaries with no duplicates
    parameter: user_data(dictionary)
    returns = dictionary of movie dictionaries with 'movie title' as key

    '''


    copy_user_data = user_data.copy()
    friends_watched = {}
    for friend in copy_user_data["friends"]:
        for movie in friend["watched"]:
            friends_watched[movie["title"]] = movie
    return friends_watched

def get_unique_watched(user_data):
    '''
    determines movies user has watched,
    friends have not

    parameter: user_data(dictionary)
    returns: list of movie dictionaries

    '''
    copy_user_data = user_data.copy()
    unique_watched = []
    friends_watched = get_friend_watched(copy_user_data)
    for movie in copy_user_data["watched"]:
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


# -----------------------------------------
# ------------- WAVE 4 --------------------
# -----------------------------------------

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
    pass

# -----------------------------------------
# ------------- WAVE 5 --------------------
# -----------------------------------------
def get_new_rec_by_genre(user_data):
    '''
    Determines list of recommended movies based on genre.
    -User has not watched movies
    -At least one friend has watched it
    - Genre is user's most watched genre


    parameter: user_data(dictionary)
    return: list of movie
    '''
    pass

