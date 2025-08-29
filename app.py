import streamlit as st
import requests

# Set up page layout
st.set_page_config(page_title="Music Recommendation System", layout="wide")

# Define API URL
API_URL = "http://127.0.0.1:8000/recommend"

# Sidebar for theme toggle
st.sidebar.title("⚙️ Settings")
dark_mode = st.sidebar.checkbox("🌙 Dark Mode")
if dark_mode:
    st.markdown(""" <style> body { background-color: #222; color: white; } </style> """, unsafe_allow_html=True)

# Main Title
st.title("🎵 Music Recommendation System")
st.write("Find the perfect song based on your input!")

# User Input Tabs
option = st.radio("Search by:", ["Song Name", "Artist Name", "Lyrics", "Keyword"], horizontal=True)

query = st.text_input("Enter your search:", placeholder="Type something...")

if st.button("🔍 Search"):
    if query:
        response = requests.get(API_URL, params={"query": query, "type": option})
        if response.status_code == 200:
            recommendations = response.json()
            
            if recommendations:
                st.subheader("🎧 Recommended Songs")
                cols = st.columns(3)
                
                for idx, song in enumerate(recommendations):
                    with cols[idx % 3]:
                        st.image(song.get("album_cover", "https://via.placeholder.com/150"), width=150)
                        st.write(f"**{song['title']}**")
                        st.write(f"Artist: {song['artist']}")
                        if 'preview_url' in song:
                            st.audio(song['preview_url'], format='audio/mp3')
                        if st.button(f"❤️ Like", key=f"like_{idx}"):
                            st.success(f"Added {song['title']} to favorites!")
            else:
                st.warning("No recommendations found. Try a different search term!")
        else:
            st.error("Error connecting to recommendation service. Please try again later.")
    else:
        st.warning("Please enter a search term.")
