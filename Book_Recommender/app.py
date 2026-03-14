from flask import Flask, render_template, request
import pickle
import pandas as pd
import numpy as np

# popular_df = pickle.load(open("model/popular.pkl", "rb"))
# books = pickle.load(open("model/books.pkl", "rb"))
# pt = pickle.load(open("model/pt.pkl", "rb"))
# similarity_score = pickle.load(open("model/similarity_score.pkl", "rb"))
popular_df = pickle.load(open("popular.pkl", "rb"))
books = pickle.load(open("books.pkl", "rb"))
pt = pickle.load(open("pt.pkl", "rb"))
similarity_score = pickle.load(open("similarity_score.pkl", "rb"))

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", 
                           book_name = list(popular_df["Book-Title"].values),
                           author = list(popular_df["Book-Author"].values),
                           image = list(popular_df["Image-URL-M"].values),
                           votes = list(popular_df["num_rating"].values),
                           rating = list(popular_df["avg_rating"].values)
                           )


@app.route("/recommend", methods=["GET", "POST"])
def recommend_ui():
    if request.method == "POST": 

        try:
            book_name = request.form.get("user_input")
            index = np.where(pt.index == book_name)[0][0]
            similar_items = sorted(list(enumerate(similarity_score[index])), key=lambda x: x[1], reverse=True)[1:9]
        
            data = list()
            for i in similar_items:
                item = []
                temp_df = books[books["Book-Title"] == pt.index[i[0]]]
                item.extend(list(temp_df.drop_duplicates("Book-Title")["Book-Title"].values))
                item.extend(list(temp_df.drop_duplicates("Book-Title")["Book-Author"].values))
                item.extend(list(temp_df.drop_duplicates("Book-Title")["Image-URL-M"]))
                data.append(item)

            for i in data:
                print(i)

            return render_template("recommend.html", data = data)
        except Exception as e:
            return render_template("recommend.html", error = "No recommendations found. Please check if you've entered correct book title!")

    return render_template("recommend.html")  

if __name__ == "__main__":
    app.run(debug=True)


