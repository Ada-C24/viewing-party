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

# -----------------------------------------
# ------------- WAVE 2 --------------------
# -----------------------------------------


# -----------------------------------------
# ------------- WAVE 3 --------------------
# -----------------------------------------

        
# -----------------------------------------
# ------------- WAVE 4 --------------------
# -----------------------------------------

# -----------------------------------------
# ------------- WAVE 5 --------------------
# -----------------------------------------

