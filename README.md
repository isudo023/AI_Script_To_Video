# 🎬 AI Script To Video Generator

An AI-powered Hindi Script-to-Video Generator built using Python, Streamlit, Edge TTS, MoviePy, and FFmpeg.

This application converts Hindi text scripts into complete landscape videos with AI-generated voiceovers, subtitles, colourful visual backgrounds, background music, and smooth transitions.

Run The App : https://aiscripttovideo-etfuk9mmcmht4ecy4rdf5g.streamlit.app/
## ✨ Features

- **Script Upload:** Upload Hindi scripts in TXT or DOCX format.
- **Script Input:** Paste your script directly into the application.
- **Script Analysis:** Automatically calculates word count and estimated narration duration.
- **AI Voice Generation:** Converts Hindi text into natural-sounding speech using Microsoft Edge TTS.
- **Automatic Subtitles:** Generates synchronized Hindi subtitles.
- **Visual Generation:** Creates colourful gradient backgrounds with abstract visual elements.
- **Background Music:** Adds background music to the generated video.
- **Smooth Transitions:** Uses crossfade transitions between visual sections.
- **Video Rendering:** Generates high-quality 1080p landscape videos.
- **Download Option:** Preview and download the final MP4 video through the Streamlit interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Edge TTS | Hindi voice generation |
| MoviePy | Video editing and composition |
| FFmpeg | Video processing and subtitle integration |
| Pillow (PIL) | Visual background generation |
| Python-docx | DOCX script reading |

## 📁 Project Structure

```text
AI_Script_To_Video/
│
├── assets/
│   ├── intro/
│   ├── outro/
│   └── music/
│       └── background.mp3
│
├── data/
│
├── output/
│   ├── audio/
│   ├── images/
│   ├── subtitles/
│   └── videos/
│
├── src/
│   ├── script_reader.py
│   ├── voice_generator.py
│   ├── visual_generator.py
│   ├── subtitle_generator.py
│   └── video_generator.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/isudo023/AI_Script_To_Video.git
```

### 2. Navigate to the project directory

```bash
cd AI_Script_To_Video
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install FFmpeg

FFmpeg is required for video processing, audio combination, and subtitle integration.

Download it from:

https://ffmpeg.org/download.html

Make sure FFmpeg is added to your system PATH.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🚀 How to Use

1. Open the Streamlit application.
2. Upload a Hindi script in TXT or DOCX format, or paste your script.
3. Process the script.
4. Review the word count and estimated narration duration.
5. Click the video generation option.
6. Wait while the application generates the voice, subtitles, visuals, and final video.
7. Preview and download your completed MP4 video.

## 🎙️ Voice Generation

The project uses Microsoft Edge TTS with the Hindi female voice:

`hi-IN-SwaraNeural`

The voice generator supports long scripts by splitting the text into smaller chunks and combining the generated audio.

## 🎞️ Video Specifications

| Specification | Details |
|---|---|
| Resolution | 1920 × 1080 |
| Orientation | Landscape |
| Frame Rate | 24 FPS |
| Video Format | MP4 |
| Video Codec | H.264 |
| Subtitles | Hindi, automatically generated |
| Transitions | Crossfade |
| Background Audio | Optional |

## 🔮 Future Improvements

- Multiple voice options and languages.
- More customizable video themes and backgrounds.
- AI-generated images based on script content.
- Intro and outro customization.
- Additional subtitle styles.
- Direct YouTube video publishing.
- Cloud deployment for online video generation.

## 👩‍💻 Developer

**Developed by:** [isudo023](https://github.com/isudo023)

This project was developed as a hands-on exploration of Generative AI, Python automation, text-to-speech technology, video processing, and application development.

## 📜 License

This project is open-source and available for learning and personal experimentation. A formal license can be added to define reuse and distribution permissions.
