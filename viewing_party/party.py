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

