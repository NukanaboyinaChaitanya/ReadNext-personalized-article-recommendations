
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

    # Convert entered ID and dataset IDs to strings
    user_id = str(user_id).strip()

    user_ids = (
        interactions["personId"]
        .astype(str)
        .str.replace(r"\.0$", "", regex=True)
        .str.strip()
    )

    # Find articles read by this user
    user_article_ids = interactions.loc[
        user_ids == user_id, "contentId"
    ].unique()

    print("Entered User ID:", user_id)
    print("Reading history found:", len(user_article_ids))

    # If user has no reading history, recommend popular articles
    if len(user_article_ids) == 0:
        return popular_articles[
            ["contentId", "title", "views"]
        ].head(5).to_dict("records")

    # Find article indices
    read_indices = articles.index[
        articles["contentId"].isin(user_article_ids)
    ].tolist()

    if len(read_indices) == 0:
        return popular_articles[
            ["contentId", "title", "views"]
        ].head(5).to_dict("records")

    # Calculate average similarity
    scores = similarity[read_indices].mean(axis=0)

    # Create recommendations
    recommendations = articles.copy()
    recommendations["score"] = scores

    # Exclude articles already read by the user
    recommendations = recommendations[
        ~recommendations["contentId"].isin(user_article_ids)
    ]

    # Return top 5 articles
    return recommendations.sort_values(
        by="score",
        ascending=False
    )[["contentId", "title", "score"]].head(5).to_dict("records")


# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    recommendations = []
    user_id = ""

    if request.method == "POST":
        user_id = request.form["user_id"].strip()
        recommendations = recommend_articles(user_id)

    return render_template(
        "index.html",
        recommendations=recommendations,
        user_id=user_id
    )


if __name__ == "__main__":
    app.run(debug=True)
