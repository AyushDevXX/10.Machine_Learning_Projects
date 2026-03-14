import pickle
import numpy as np
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.resnet50 import ResNet50, preprocess_input
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import GlobalMaxPooling2D
from sklearn.neighbors import NearestNeighbors
import cv2


feature_list = np.array(pickle.load(open("embeddings.pkl", "rb")))
file_names = pickle.load(open("filenames.pkl", "rb"))



base_model = ResNet50(weights="imagenet", include_top=False, input_shape=(224,224,3))
base_model.trainable = False


model = Sequential([
    base_model,
    GlobalMaxPooling2D(),
])

img_path = r"sample\saree.jpg"

img = image.load_img(img_path, target_size=(224, 224))
img_array = image.img_to_array(img)
expanded_img_array = np.expand_dims(img_array, axis=0)
preprocessed_image = preprocess_input(expanded_img_array)
result = model.predict(preprocessed_image).flatten()
normalized_result = result/np.linalg.norm(result)


neighbours = NearestNeighbors(n_neighbors=6, algorithm="brute", metric="euclidean")
neighbours.fit(feature_list)

distances, indices = neighbours.kneighbors([normalized_result])

print(indices)

for file_idx in indices[0][1:6]:
    # print(file_names[file_idx])
    temp_img = cv2.imread(file_names[file_idx])
    cv2.imshow("output", cv2.resize(temp_img, (512, 512)))
    cv2.waitKey(0)