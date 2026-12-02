
import re
import streamlit as st

from pathlib import Path

from src.voice_generator import generate_voice
from src.subtitle_generator import generate_subtitles
from src.visual_generator import VisualGenerator
from src.video_generator import VideoGenerator

from src.script_reader import (
    read_txt_file,
    read_docx_file,
    clean_script,
    count_words,
    estimate_duration,
    save_script
)


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="AI Script to Video Generator",
    page_icon="🎬",
    layout="wide"
)


# ----------------------------------
# HEADER
# ----------------------------------

st.title("🎬 AI Script-to-Video Generator")

st.subheader(
    "Transform your Hindi scripts into complete narrated videos."
)

st.write(
    "Upload or paste your script and generate a video "
    "with Hindi narration, colourful visuals, subtitles, "
    "background music and smooth transitions."
)

st.divider()


# ----------------------------------
# SIDEBAR
# ----------------------------------

st.sidebar.title("Project Settings")

st.sidebar.info(
    "Current project: Hindi Psychology / Educational Videos"
)

words_per_minute = st.sidebar.slider(
    "Narration speed (words per minute)",
    min_value=80,
    max_value=160,
    value=115,
    step=5
)

st.sidebar.caption(
    "Used to estimate the script duration."
)


# ----------------------------------
# SCRIPT INPUT
# ----------------------------------

st.header("1. Upload Your Script")

uploaded_file = st.file_uploader(
    "Upload your Hindi script",
    type=["txt", "docx"]
)

st.caption("Supported formats: TXT and DOCX")

st.divider()

st.header("2. Or Paste Your Script")

pasted_text = st.text_area(
    "Paste your complete script here",
    height=250,
    placeholder="अपनी हिंदी स्क्रिप्ट यहाँ लिखें या पेस्ट करें..."
)


# ----------------------------------
# PROCESS SCRIPT
# ----------------------------------

if st.button(
    "Process My Script",
    type="primary",
    use_container_width=True
):

    try:

        script_text = ""

        if uploaded_file is not None:

            if uploaded_file.name.lower().endswith(".txt"):
                script_text = read_txt_file(uploaded_file)

            elif uploaded_file.name.lower().endswith(".docx"):
                script_text = read_docx_file(uploaded_file)

        elif pasted_text.strip():

            script_text = pasted_text

        else:

            st.error(
                "Please upload a script or paste some text."
            )

            st.stop()

        script_text = clean_script(script_text)

        if not script_text.strip():

            st.error("Your script appears to be empty.")
            st.stop()

        if len(script_text) < 50:

            st.warning(
                "This script is very short. "
                "Please check whether the complete text was uploaded."
            )

        total_words = count_words(script_text)

        duration = estimate_duration(
            total_words,
            words_per_minute
        )

        st.session_state["processed_script"] = script_text
        st.session_state["script_words"] = total_words
        st.session_state["script_duration"] = duration

        st.session_state["script_filename"] = (
            Path(uploaded_file.name).stem
            if uploaded_file is not None
            else "pasted_script"
        )

        st.success(
            "Your script has been processed successfully!"
        )

    except Exception as error:

        st.error(f"Something went wrong: {error}")


# ----------------------------------
# DISPLAY RESULTS
# ----------------------------------

if "processed_script" in st.session_state:

    script_text = st.session_state["processed_script"]

    total_words = st.session_state["script_words"]

    duration = st.session_state["script_duration"]

    st.divider()

    st.header("3. Script Analysis")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Total Words",
            f"{total_words:,}"
        )

    with col2:

        st.metric(
            "Estimated Duration",
            f"{int(duration)} min "
            f"{int((duration % 1) * 60)} sec"
        )

    with col3:

        st.metric(
            "Video Length",
            "30+ minutes" if duration >= 30
            else "Below 30 minutes"
        )

    st.divider()

    st.header("4. Script Preview")

    st.text_area(
        "Processed Hindi Script",
        value=script_text,
        height=350,
        disabled=True
    )

    st.divider()

    # ----------------------------------
    # SAVE SCRIPT
    # ----------------------------------

    st.header("5. Save Your Script")

    filename = st.text_input(
        "Script filename",
        value=st.session_state["script_filename"]
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "Save Script",
            use_container_width=True
        ):

            try:

                saved_path = save_script(
                    script_text,
                    filename
                )

                st.success(
                    f"Script saved successfully: {saved_path}"
                )

            except Exception as error:

                st.error(f"Save failed: {error}")

    with col2:

        st.download_button(
            label="Download Processed TXT",
            data=script_text.encode("utf-8"),
            file_name=f"{filename}.txt",
            mime="text/plain",
            use_container_width=True
        )

    st.divider()

    # ----------------------------------
    # COMPLETE VIDEO GENERATION
    # ----------------------------------

    st.header("6. Generate Complete Video")

    st.write(
        "Your script will be converted into a complete "
        "1080p video with narration, visuals, subtitles, "
        "music and transitions."
    )

    if st.button(
        "Generate Complete Video",
        type="primary",
        use_container_width=True
    ):

        try:

            safe_filename = re.sub(
                r"[^a-zA-Z0-9_-]",
                "_",
                filename.strip()
            )

            if not safe_filename:
                safe_filename = "final_video"

            # STEP 1: Generate Hindi narration

            with st.spinner(
                "Step 1/4: Generating Hindi narration..."
            ):

                audio_path, actual_duration = generate_voice(
                    text=script_text,
                    filename=safe_filename
                )

            st.success("Hindi narration generated!")

            # STEP 2: Generate subtitles

            with st.spinner(
                "Step 2/4: Generating Hindi subtitles..."
            ):

                subtitle_path = (
                    Path("output/subtitles")
                    / f"{safe_filename}.srt"
                )

                generate_subtitles(
                    text=script_text,
                    output_file=str(subtitle_path)
                )

            st.success("Hindi subtitles generated!")

            # STEP 3: Generate visuals

            with st.spinner(
                "Step 3/4: Creating colourful visuals..."
            ):

                visual_generator = VisualGenerator()

                images = visual_generator.generate_visuals(5)

            st.success("Background visuals generated!")

            # STEP 4: Create final video

            with st.spinner(
                "Step 4/4: Creating your final video..."
            ):

                music_file = Path(
                    "assets/music/background.mp3"
                )

                music_path = (
                    str(music_file)
                    if music_file.exists()
                    else None
                )

                video_generator = VideoGenerator()

                video_path = video_generator.create_video(
                    images=images,
                    audio_path=audio_path,
                    output_filename=f"{safe_filename}_video.mp4",
                    subtitle_path=str(subtitle_path),
                    music_path=music_path
                )

            st.session_state["generated_video"] = str(
                video_path
            )

            st.success(
                f"Your complete video is ready! "
                f"Actual narration duration: "
                f"{actual_duration / 60:.1f} minutes."
            )

        except Exception as error:

            st.error(
                f"Video generation failed: {error}"
            )

    # ----------------------------------
    # VIDEO PREVIEW AND DOWNLOAD
    # ----------------------------------

    if "generated_video" in st.session_state:

        video_path = Path(
            st.session_state["generated_video"]
        )

        if video_path.exists():

            st.divider()

            st.header("7. Your Generated Video")

            st.video(str(video_path))

            with open(video_path, "rb") as video_file:

                st.download_button(
                    label="Download Final MP4 Video",
                    data=video_file.read(),
                    file_name=video_path.name,
                    mime="video/mp4",
                    use_container_width=True
                )


else:

    st.info(
        "Upload or paste your script and click "
        "'Process My Script' to get started."
    )


# ----------------------------------
# FOOTER
# ----------------------------------

st.divider()

st.caption(
    "AI Script-to-Video Generator | "
    "Built with Python, Edge TTS, MoviePy and Streamlit"
)
