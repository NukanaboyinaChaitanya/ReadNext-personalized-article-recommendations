
from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load saved recommendation data
data = joblib.load("recommendation_data.pkl")

articles = data["articles"]
interactions = data["interactions"]
similarity = data["similarity"]
popular_articles = data["popular_articles"]


# Recommendation function
def recommend_articles(user_id):

    user_article_ids = interactions[
        interactions["personId"] == user_id
    ]["contentId"].unique()

    read_indices = articles.index[
        articles["contentId"].isin(user_article_ids)
    ].tolist()

    if len(read_indices) == 0:
        return popular_articles[
            ["contentId", "title", "views"]
        ].head(5).to_dict("records")

    scores = similarity[read_indices].mean(axis=0)

    recommendations = articles.copy()
    recommendations["score"] = scores

    recommendations = recommendations[
        ~recommendations["contentId"].isin(user_article_ids)
    ]

    return recommendations.sort_values(
        by="score", ascending=False
    )[["contentId", "title", "score"]].head(5).to_dict("records")


# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    recommendations = []
    user_id = ""

    if request.method == "POST":

        user_id = request.form["user_id"]

        recommendations = recommend_articles(user_id)

    return render_template(
        "index.html",
        recommendations=recommendations,
        user_id=user_id
    )


if __name__ == "__main__":
    app.run(debug=True)
