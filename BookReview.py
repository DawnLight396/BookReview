import streamlit as st
import pandas as pd
import sqlite3

conn = sqlite3.connect("reviews.db")
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS reviews (
    book_title TEXT,
    review TEXT, 
    rating INTEGER
)
""")
conn.commit()

st.title("Book Reviews Website")

NewReview = st.form

if "AllReviews" not in st.session_state:
    st.session_state.all_reviews = []
with st.form("Start writing your review:"):
    book = st.text_input("Book Title")
    book_author = st.text_input("Author")
    rating = st.slider("Your Rating", 1, 5)
    review = st.text_input("Your Review")
    #st.form_submit_button("Submit Your Review")
    submit = st.form_submit_button("Submit Your Review")

if submit:
    c.execute(
      "INSERT INTO reviews VALUES (?, ?, ?, ?)",
      (book, book_author, rating, review)        
    )
    conn.commit()
    st.success("Review Saved!")

st.subheader("Read All The Reviews Here:")
df = pd.read_sql_query("SELECT * FROM REVIEWS", conn)
st.dataframe(df)
