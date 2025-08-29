from fastapi import FastAPI, Query
from typing import Dict
import pandas as pd
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS (Allows Streamlit to connect to FastAPI)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (you can restrict this later)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Load your dataset (Ensure this file path is correct)
df = pd.read_csv("spotify_millsongdata.csv")  # Ensure the dataset is in the same directory as main.py

@app.get("/recommend")
def recommend(query: str = Query(..., title="Search Query"), type: str = Query("Song Name", title="Search Type")):
    """
    Recommend songs based on a query (song name, artist, or lyrics).
    """

    # Convert query to lowercase
    query = query.lower()

    # Update column names based on your dataset
    column_map = {
        "song name": "song",  # Your dataset has 'song' instead of 'track_name'
        "artist name": "artist",  # Check this in your dataset
        "lyrics": "text"  # If lyrics are stored under a different column, update this
    }

    if type.lower() not in column_map:
        return {"error": "Invalid search type. Use 'Song Name', 'Artist Name', or 'Lyrics'."}

    # Apply filter based on user input
    column = column_map[type.lower()]
    results = df[df[column].str.lower().str.contains(query, na=False)]

    # Get top 5 recommended songs
    recommendations = results[['song', 'artist']].head(5).values.tolist()

    if not recommendations:
        return {"message": "No matching songs found."}

    return {
        "recommendations": [{"title": song, "artist": artist} for song, artist in recommendations]
    }
