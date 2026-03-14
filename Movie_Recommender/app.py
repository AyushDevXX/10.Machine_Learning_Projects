import streamlit as st
import pickle
import numpy as np
from helper import recommend

movies_df = pickle.load(open("movies.pkl", "rb"))

movies_list = movies_df["title"].to_numpy()
movies_list = list(movies_list)


st.title("Movie Recommender System")

selected_movie_name = st.selectbox(
    "Select a movie below to get 5 similar recommendations",
    movies_list
)

# if st.button("Recommend"):
#     rec_movies, rec_movies_posters = recommend(selected_movie_name)
#     col1, col2, col3, col4, col5 = st.columns(5)
#     with col1:
#         st.text(rec_movies[0])
#         st.image(rec_movies_posters[0])
#     with col2:
#         st.text(rec_movies[1])
#         st.image(rec_movies_posters[1])

#     with col3:
#         st.text(rec_movies[2])
#         st.image(rec_movies_posters[2])
#     with col4:
#         st.text(rec_movies[3])
#         st.image(rec_movies_posters[3])
#     with col5:
#         st.text(rec_movies[4])
#         st.image(rec_movies_posters[4])


if st.button("Recommend"):
    rec_movies, rec_movies_posters = recommend(selected_movie_name)
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.text(rec_movies[0])
        if rec_movies_posters[0] != "Error":
            st.image(rec_movies_posters[0])
        else:
            st.write("Poster not available")

    with col2:
        st.text(rec_movies[1])
        if rec_movies_posters[1] != "Error":
            st.image(rec_movies_posters[1])
        else:
            st.write("Poster not available")

    with col3:
        st.text(rec_movies[2])
        if rec_movies_posters[2] != "Error":
            st.image(rec_movies_posters[2])
        else:
            st.write("Poster not available")

    with col4:
        st.text(rec_movies[3])
        if rec_movies_posters[3] != "Error":
            st.image(rec_movies_posters[3])
        else:
            st.write("Poster not available")

    with col5:
        st.text(rec_movies[4])
        if rec_movies_posters[4] != "Error":
            st.image(rec_movies_posters[4])
        else:
            st.write("Poster not available")




