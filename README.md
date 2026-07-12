# 📹 AI Video Summarizer & Quiz Generator

An interactive local web application built with **Streamlit** and the modern **Google GenAI SDK** (`gemini-2.5-flash`). This application allows you to upload local video files directly from your computer, securely transmit them to Gemini's multimodal engine, and automatically generate comprehensive structured summaries alongside an interactive multiple-choice quiz.

---

## 🚀 Features
- **Local File Processing:** Supports `.mp4`, `.mov`, and `.avi` file uploads directly from your operating system.
- **Native Multimodal Analysis:** Leverages `gemini-2.5-flash` to process video frames and audio natively without requiring pre-existing subtitles or manual transcription.
- **Quiz Engine:** Automatically designs a 3-question multiple-choice quiz based entirely on the contents of the uploaded media.
- **Modern Key Support:** Built to handle the latest Google Cloud secure API keys (the `AQ.` token string format).
- **Auto-Cleanup:** Safely purges temporary storage files from both your local system and Google’s servers after processing to keep your workspace secure.

---

## 🛠️ Prerequisites & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/mayushhoon/ai-video-summarizer-quiz-generator.git
```
```bash
cd ai-video-summarizer-quiz-generator
```
    
### 2. Set Up a Python Virtual Environment
It is highly recommended to run this inside an isolated virtual environment:

```bash
python -m venv venv
```
```bash
# On Windows
venv\Scripts\activate
```
```bash
# On macOS/Linux
source venv/Scripts/activate
```

### 3. Install Required Dependencies
Ensure you have a `requirements.txt` file in your project directory containing the following lines:<br>

```bash
streamlit
python-dotenv
youtube-transcript-api
google-genai
```

Then install them using `pip`:

```bash 
pip install -r requirements.txt
```

## 🔑 Environment Configuration

1. Obtain a free Gemini API Key from the official Google AI Studio Console.
2. Create a new file named `.env` in the root folder of your project.
3. Add your key directly to the file using the variable name below:
```
    GEMINI_API_KEY=YourActualGoogleGenAIkeyhere
```

> ⚠️ **Important Security Note:** Do not include spaces, quotes, or brackets around your API key string. Ensure your `.gitignore` file includes `.env` so you do not accidentally expose your secure credentials publicly on GitHub.

---

## 🖥️ How to Run the App

Execute the app from your active terminal:

```bash
streamlit run app.py
```

Streamlit will automatically initialize the local server and open your default browser to `http://localhost:8501`. 

1. Use the file drag-and-drop interface to upload your targeted video.
2. Click the **Analyze Uploaded Video** button.
3. Keep the browser open while the progress indicator works (processing time depends heavily on your local upload speeds and video duration).
4. Review the generated core breakdown and test your knowledge against the AI quiz!

---

## 💡 Troubleshooting & Limitations
- **File Size Caps:** Streamlit has a default file upload limit of 200MB. For larger videos, optimize them locally or adjust Streamlit's server configuration.
- **Processing Time:** Unlike simple text models, video analysis requires the AI to interpret heavy frame data. Expect a processing window between 30 seconds to 2 minutes per file execution.
