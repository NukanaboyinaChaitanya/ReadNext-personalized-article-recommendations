# Personalized Article Recommendation System

## 1. Project Overview

The Personalized Article Recommendation System is a machine learning project that recommends articles to users based on their reading history.

The system uses the articles a user has viewed to find similar articles and suggest the top 5 recommendations.

The project uses Natural Language Processing (NLP) techniques to understand article content and calculate similarity between articles.

## 2. Problem Statement

Users may find it difficult to discover articles that match their interests.

The goal of this project is to build a recommendation system that suggests relevant articles based on a user's previous reading activity.

The system takes a user ID as input and returns the top 5 recommended articles with similarity scores.

## 3. Dataset

The project uses the **Articles Sharing and Reading from CI&T Deskdrop** dataset from Kaggle.

Dataset link:  
https://www.kaggle.com/datasets/gspmoreira/articles-sharing-reading-from-cit-deskdrop

The dataset contains two CSV files:

### shared_articles.csv

Contains article information such as:

- Content ID
- Article title
- Article text
- Language
- Content type

### users_interactions.csv

Contains user interaction information such as:

- User ID
- Content ID
- Interaction type
- Timestamp

## 4. Technologies Used

- Python
- Jupyter Notebook
- Pandas
- Scikit-learn
- Natural Language Processing (NLP)
- TF-IDF
- Cosine Similarity

## 5. Project Workflow

### Step 1: Data Loading

Loaded the article data and user interaction data from the CSV files using Pandas.

### Step 2: Data Preprocessing

- Selected English articles.
- Selected the required columns from both datasets.
- Filtered user interactions to include article views.
- Combined the article title and article text into a single text column.

### Step 3: TF-IDF

Used TF-IDF (Term Frequency-Inverse Document Frequency) to convert article text into numerical values.

This helps the system compare articles based on the words they contain.

### Step 4: Cosine Similarity

Used cosine similarity to calculate how similar the articles are to each other.

The similarity matrix contains similarity scores between the articles.

### Step 5: Article Recommendation

Created a recommendation function that:

1. Takes a user ID as input.
2. Finds the articles viewed by that user.
3. Finds articles similar to the user's reading history.
4. Excludes articles the user has already viewed.
5. Returns the top 5 recommended articles with similarity scores.

## 6. How to Run the Project

1. Download the dataset from Kaggle.
2. Place the following files in the project folder:
   - `shared_articles.csv`
   - `users_interactions.csv`
3. Open the Jupyter Notebook in VS Code.
4. Run the notebook cells in order.
5. Enter a user ID to get article recommendations.

Example:

```python
user_id = interactions["personId"].iloc[0]

recommend_articles(user_id)
```

The output contains the recommended article IDs, article titles, and similarity scores.

## 7. Expected Output

The system returns the top 5 articles recommended for the selected user.

The output includes:

- Content ID
- Article title
- Similarity score

The similarity score indicates how closely the recommended article matches the user's reading history.

## 8. Project Outcome

This project demonstrates how NLP and content-based filtering can be used to build a personalized article recommendation system.

The system uses article content and user reading history to recommend articles that are similar to the user's interests.

## 9. Future Improvements

- Evaluate the recommendation system using Precision@5 and Recall@5.
- Add a strategy for users with no reading history.
- Build a simple web application for recommendations.

## 10. Author

**Chaitanya Nukanaboyina**

