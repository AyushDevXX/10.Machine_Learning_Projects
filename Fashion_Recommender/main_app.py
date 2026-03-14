import streamlit as st
import os
from PIL import Image
import pickle
import numpy as np
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.resnet50 import ResNet50, preprocess_input
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import GlobalMaxPooling2D
from sklearn.neighbors import NearestNeighbors



st.title("Fashion Recommender System")


feature_list = np.array(pickle.load(open("embeddings.pkl", "rb")))
file_names = pickle.load(open("filenames.pkl", "rb"))


base_model = ResNet50(weights="imagenet", include_top=False, input_shape=(224,224,3))
base_model.trainable = False


model = Sequential([
    base_model,
    GlobalMaxPooling2D(),
])


def extract_features(img_path, model):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    expanded_img_array = np.expand_dims(img_array, axis=0)
    preprocessed_image = preprocess_input(expanded_img_array)
    result = model.predict(preprocessed_image).flatten()
    normalized_result = result/np.linalg.norm(result)

    return normalized_result


def recommend(features, feature_list):
    neighbours = NearestNeighbors(n_neighbors=6, algorithm="brute", metric="euclidean")
    neighbours.fit(feature_list)
    distances, indices = neighbours.kneighbors([features])
    return indices



def save_upload(uploaded_file):
    try:
        with open(os.path.join("uploads", uploaded_file.name), "wb") as f:
            f.write(uploaded_file.getbuffer())
            return True
    except:
        return False



# file upload
uploaded_file = st.file_uploader("Choose a file", type=["jpg", "png"])
if uploaded_file is not None:
    if save_upload(uploaded_file) == True:
        # display the file
        display_image = Image.open(uploaded_file)
        st.image(display_image, caption='Uploaded Image', width=300)
        # feature extraction
        features = extract_features(os.path.join("uploads", uploaded_file.name), model)
        # st.text(features)
        # similarity search
        indices = recommend(features, feature_list)
        # displaying the final images
        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            st.image(file_names[indices[0][1]])
        with col2:
            st.image(file_names[indices[0][2]])
        with col3:
            st.image(file_names[indices[0][3]])
        with col4:
            st.image(file_names[indices[0][4]])
        with col5:
            st.image(file_names[indices[0][5]])
    else:
        st.error("Error: Unable to save the file")


