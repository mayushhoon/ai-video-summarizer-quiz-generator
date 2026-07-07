import os
import time
import tempfile
import streamlit as st
from dotenv import load_dotenv
from google import genai  

# Load local environment variables
load_dotenv()

st.set_page_config(page_title="AI Video Summarizer & Quiz", layout="centered")

# --- API Key Setup ---
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except:
    api_key = os.getenv("GEMINI_API_KEY", "")

# --- User Interface ---
st.title("📹 Local Video Summarizer & Quiz Generator")
st.write("Upload a video from your computer to extract insights and test your knowledge.")

with st.sidebar:
    st.header("Settings")
    if api_key:
        st.success("API Key loaded successfully!")
    else:
        api_key = st.text_input("Enter your Gemini API Key:", type="password")

uploaded_file = st.file_uploader("Upload a video file", type=["mp4", "mov", "avi"])

if st.button("Analyze Uploaded Video"):
    if not api_key:
        st.error("Please provide a Gemini API key.")
    elif uploaded_file is None:
        st.error("Please upload a video file first.")
    else:
        with st.spinner("Uploading and analyzing video... This might take a minute or two!"):
            try:
                client = genai.Client(api_key=api_key)
                
                # Save the uploaded file temporarily
                with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
                    tmp_file.write(uploaded_file.getvalue())
                    video_path = tmp_file.name

                st.info("Uploading file to Google servers...")
                video_file = client.files.upload(file=video_path)

                # Wait for Google to process the video frames
                st.info("Processing video frames...")
                
                # Check state (handling both object and string returns based on version)
                def get_state(v_file):
                    return v_file.state.name if hasattr(v_file.state, 'name') else v_file.state
                    
                while get_state(video_file) == "PROCESSING":
                    time.sleep(3)
                    # Refresh the file status
                    video_file = client.files.get(name=video_file.name)

                if get_state(video_file) == "FAILED":
                    st.error("Gemini failed to process the video.")
                else:
                    st.info("Generating summary and quiz...")
                    # Generate the content
                    prompt = """
                    Based on the video provided, please provide:
                    1. A concise, well-structured summary.
                    2. A 5-question multiple-choice quiz based on the content, including the correct answers at the bottom.
                    """
                    
                    response = client.models.generate_content(
                        model='gemini-2.5-flash', 
                        contents=[video_file, prompt]
                    )
                    
                    st.markdown("### Results")
                    st.markdown(response.text)
                    
                    # Clean up the file from Google's servers
                    client.files.delete(name=video_file.name)

            except Exception as e:
                st.error(f"An error occurred: {e}")
                
            finally:
                # Delete the temporary file from your local computer
                if 'video_path' in locals() and os.path.exists(video_path):
                    os.remove(video_path)

#streamlit run app.py