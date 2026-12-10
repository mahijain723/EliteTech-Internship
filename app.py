import streamlit as st
import joblib
import nltk
import re
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# ----------------------------------------------------
# Download NLTK Resources
# ----------------------------------------------------

nltk.download("stopwords")
nltk.download("wordnet")

# ----------------------------------------------------
# Page Configuration
# ----------------------------------------------------

st.set_page_config(
    page_title="Sentiment Analysis",
    page_icon="😊",
    layout="centered"
)

# ----------------------------------------------------
# Load Model
# ----------------------------------------------------

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(BASE_DIR / "sentiment_model.pkl")
tfidf = joblib.load(BASE_DIR / "tfidf_vectorizer.pkl")
# ----------------------------------------------------
# Text Preprocessing
# ----------------------------------------------------

lemmatizer = WordNetLemmatizer()

stop_words = set(stopwords.words("english"))

# Keep Negation Words
stop_words.discard("not")
stop_words.discard("no")
stop_words.discard("nor")


def clean_text(text):

    text = text.lower()

    text = re.sub(r"[^a-zA-Z\s]", "", text)

    words = text.split()

    words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word not in stop_words
    ]

    return " ".join(words)

# ----------------------------------------------------
# Sidebar
# ----------------------------------------------------

st.sidebar.title("📌 Project Information")

st.sidebar.markdown("---")

st.sidebar.markdown("""
### 🤖 Model
      Logistic Regression


### 📝 Vectorizer
       TF-IDF
                   

### 📂 Dataset
      Amazon Reviews

### 🎯 Accuracy
      87%

""")

# ----------------------------------------------------
# Main Title
# ----------------------------------------------------

st.title("😊 Sentiment Analysis \n")

st.write(
    "Analyze Amazon product reviews and predict whether the sentiment is **Positive** or **Negative**."
)

st.divider()

# ----------------------------------------------------
# User Input
# ----------------------------------------------------

review = st.text_input(
    "📝 Enter Your Review",
    placeholder="Type your review here..."
)

# ----------------------------------------------------
# Automatic Prediction
# ----------------------------------------------------

if review.strip():

    clean_review = clean_text(review)

    review_vector = tfidf.transform([clean_review])

    prediction = model.predict(review_vector)[0]

    probability = model.predict_proba(review_vector)

    confidence = max(probability[0]) * 100

    st.divider()

    st.subheader("Prediction Result")

    if prediction == "Positive":

        st.success(f"😊 Positive Review")

    else:

        st.error(f"😞 Negative Review")

    st.write(f"### Confidence : {confidence:.2f}%")

    st.progress(confidence / 100)

else:

    st.info("Enter a review to get prediction.")

# ----------------------------------------------------
# Footer
# ----------------------------------------------------

st.divider()

# st.markdown(
#     """
#     <div style='text-align:center;color:gray;font-size:14px;'>
#     Made with ❤️ using Streamlit
#     </div>
#     """,
#     unsafe_allow_html=True
# )