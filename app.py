import os
import streamlit as st
from dotenv import load_dotenv
from youtube_transcript_api import YouTubeTranscriptApi
import google.generativeai as genai

# 1. Load local environment variables (if running locally)
load_dotenv()

# Configure the Streamlit page
st.set_page_config(page_title="AI Video Summarizer & Quiz", layout="centered")

# --- Helper Functions ---
def get_transcript(youtube_url):
    try:
        # Check if it is a shortened 'youtu.be' URL
        if "youtu.be" in youtube_url:
            video_id = youtube_url.split("/")[-1].split("?")[0]
        # Otherwise, check if it's a standard 'youtube.com' URL
        elif "v=" in youtube_url:
            video_id = youtube_url.split("v=")[1].split("&")[0]
        else:
            return "Error: Could not recognize the YouTube URL format."
            
        # Notice the added parentheses () and the new .fetch() method
        transcript_data = YouTubeTranscriptApi().fetch(video_id)
        # Combine the transcript chunks into a single string
        transcript = " ".join([item["text"] for item in transcript_data])
        return transcript
    except Exception as e:
        return f"Error: {str(e)}"

def generate_content(transcript, api_key):
    genai.configure(api_key=api_key)
    # Using Gemini Flash for fast, cost-effective generation
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    prompt = f"""
    Based on the following video transcript, please provide:
    1. A concise, well-structured summary of the video.
    2. A 3-question multiple-choice quiz based on the content, including the correct answers at the bottom.
    
    Transcript: {transcript}
    """
    response = model.generate_content(prompt)
    return response.text

# --- User Interface ---
# 2. Safely grab the API key from Streamlit Secrets (Cloud) OR the .env file (Local)
# REPLACE IT WITH THIS:
try:
    # First, try to grab it from Streamlit's cloud secrets
    api_key = st.secrets["GEMINI_API_KEY"]
except:
    # If that fails (like when running locally), grab it from the .env file
    api_key = os.getenv("GEMINI_API_KEY", "")

st.title("📹 AI Video Summarizer & Quiz Generator")
st.write("Extract insights and test your knowledge from any YouTube video with captions.")

with st.sidebar:
    st.header("Settings")
    if api_key:
        st.success("API Key successfully loaded from environment!")
    else:
        api_key = st.text_input("Enter your Gemini API Key:", type="password")
        st.markdown("[Get a free Gemini API key here](https://aistudio.google.com/app/apikey)")

url = st.text_input("Enter YouTube Video URL (e.g., https://ww.youtube.com/watch?v=...)")

if st.button("Analyze Video"):
    if not api_key:
        st.error("Please provide a Gemini API key.")
    elif not url:
        st.error("Please enter a valid YouTube URL.")
    else:
        with st.spinner("Fetching transcript and generating content..."):
            transcript = get_transcript(url)
            
            if "Error:" in transcript:
                # This will now print the EXACT error the YouTube API is throwing
                st.error(f"Here is the exact issue: {transcript}")
            else:
                try:
                    result = generate_content(transcript, api_key)
                    st.markdown("### Results")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"An error occurred with the AI generation: {e}")