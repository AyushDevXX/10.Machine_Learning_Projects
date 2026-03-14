import tensorflow
from tensorflow.keras.models import Sequential
from tensorflow.keras.preprocessing import image
from tensorflow.keras.layers import GlobalMaxPooling2D
from tensorflow.keras.applications.resnet50 import ResNet50, preprocess_input
import numpy as np
import os
from tqdm import tqdm
import pickle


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


# creating a list of image names
file_names = list()

for file in os.listdir("images"):
    file_names.append(os.path.join("images", file))


# creating a list of features(array) extracted by the model prediction
feature_list = list()

for file in tqdm(file_names):
    feature_list.append(extract_features(file, model))


print(np.array(feature_list).shape)

pickle.dump(feature_list, open("embeddings.pkl", "wb"))
pickle.dump(file_names, open("filenames.pkl", "wb"))







