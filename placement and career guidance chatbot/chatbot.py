import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("career_data.csv")

# Show column names
print("Columns found:", df.columns)

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

vectorizer = TfidfVectorizer(stop_words="english")

# Convert questions to vectors
X = vectorizer.fit_transform(df["Question"])

def get_response(query):

    query_vector = vectorizer.transform([query])

    similarity = cosine_similarity(
        query_vector,
        X
    )

    index = similarity.argmax()

    score = similarity.max()

    print("Similarity Score:", score)

    if score < 0.7:
        return "Sorry, I don't have information about that. Please ask a career or placement related question."

    print(df.iloc[index])

    return df.iloc[index]["Answer"]

print("🎯 AI Career & Placement Assistant")
print("Type 'exit' to stop")

if __name__ == "__main__":

    print("🎯 AI Career & Placement Assistant")
    print("Type 'exit' to stop")

    while True:

        q = input("\nYou: ")

        if q.lower() == "exit":
            break

        print("Bot:", get_response(q))    