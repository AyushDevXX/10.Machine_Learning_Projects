import pickle
import requests
import numpy as np
import time

new_df = pickle.load(open("movies.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))



def fetch_poster(movie_id):
    try:
        url = "https://api.themoviedb.org/3/movie/{}?api_key=c25d9c359f32ac1efdd9d72192ccc3d9&language=en-US".format(movie_id)
        response = requests.get(url)
        data = response.json()
        poster_path = data['poster_path']
        full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
        return full_path
    except Exception as e:
        # print(e)
        return "Error"


# def fetch_poster(movie_id):
#     try:
#         url = "https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id)
#         headers = {
#             "User-Agent": "Mozilla/5.0",  # Fake a browser request
#             "Accept": "application/json",
#             "Connection": "keep-alive"
#         }
#         response = requests.get(url, headers=headers, timeout=10)
#         response.raise_for_status()  # Raise error for bad response (4xx, 5xx)

#         data = response.json()
#         poster_path = data.get('poster_path')
#         if poster_path:
#             return "https://image.tmdb.org/t/p/w500/" + poster_path
#         else:
#             return "Poster not found"
#     except Exception as e:
#         print(f"Error fetching poster for movie ID {movie_id}: {e}")
#         return "Error"



def recommend(movie):
    movie_index = new_df[new_df["title"] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key= lambda x: x[1])[1:6]

    rec_movies = list()
    rec_movies_posters = list()
    for i in movies_list:
        movie_id = new_df.loc[i[0], "movie_id"]   # movie id nikaal rahe hai 
        rec_movies.append(new_df.loc[i[0]]["title"])
        # time.sleep(1)
        rec_movies_posters.append(fetch_poster(int(movie_id)))  # fetching the poster from api

    return rec_movies, rec_movies_posters



if __name__ == "__main__":
    print(recommend("El Mariachi"))
    # print(fetch_poster(285))