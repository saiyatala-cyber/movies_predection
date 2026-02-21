import streamlit as st
import requests

st.set_page_config(page_title="Cinema AI", page_icon="🎬")

st.title("🎬 Movie Success Predictor")
st.write("Enter your movie details to see if you have the next **Bahubali** on your hands!")

# Sidebar for Inputs
st.sidebar.header("Movie Production Details")
movie_name = st.sidebar.text_input("Movie Title", "Bahubali 3")
budget = st.sidebar.number_input("Budget (in Crores ₹)", 1, 2000, 1000)
screens = st.sidebar.slider("Screen Count (in Thousands)", 500, 10000, 2000)

if st.button("Analyze Box Office Potential"):
    # Connect to FastAPI
    api_url = "http://127.0.0.1:8000/predict_movie"
    params = {"name": movie_name, "budget": budget, "screens": screens}
    
    try:
        response = requests.get(api_url, params=params)
        data = response.json()
        
        # Display Results
        st.subheader(f"Analysis for: {data['movie_name']}")
        
        if "BLOCKBUSTER" in data["status"]:
            st.success(f"## {data['status']}")
            st.balloons()
        else:
            st.warning(f"## {data['status']}")
            
        st.metric("Probability of Hit", data["hit_probability"])
        st.info(f"💡 AI Insight: {data['insight']}")
        
    except Exception as e:
        st.error(f"🚨 Ensure the FastAPI 'Brain' is running in Terminal 1! Error: {e}")