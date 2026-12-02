
import asyncio
import re
import subprocess
import tempfile
from pathlib import Path

import edge_tts


DEFAULT_VOICE = "hi-IN-SwaraNeural"


def split_text(text, max_chars=2500):
    """
    Split long scripts into smaller chunks.
    Keeps paragraph breaks wherever possible.
    """
    paragraphs = [
        p.strip() for p in text.split("\n")
        if p.strip()
    ]

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:
        if len(paragraph) > max_chars:
            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = ""

            words = paragraph.split()
            part = ""

            for word in words:
                if len(part) + len(word) + 1 > max_chars:
                    if part:
                        chunks.append(part)
                    part = word
                else:
                    part = f"{part} {word}".strip()

            if part:
                chunks.append(part)

        elif len(current_chunk) + len(paragraph) + 2 <= max_chars:
            current_chunk = (
                f"{current_chunk}\n{paragraph}".strip()
            )
        else:
            if current_chunk:
                chunks.append(current_chunk)
            current_chunk = paragraph

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


async def generate_chunk(
    text,
    output_file,
    voice,
    rate,
    pitch
):
    """
    Generate one MP3 audio chunk.
    """
    communicate = edge_tts.Communicate(
        text=text,
        voice=voice,
        rate=rate,
        pitch=pitch
    )

    await communicate.save(str(output_file))


def get_audio_duration(audio_path):
    """
    Get actual audio duration using FFprobe.
    """
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(audio_path)
        ],
        capture_output=True,
        text=True,
        check=True
    )

    return float(result.stdout.strip())


def generate_voice(
    text,
    filename="narration",
    voice=DEFAULT_VOICE,
    rate="+0%",
    pitch="+0Hz"
):
    """
    Generate Hindi narration and combine all chunks
    into one final MP3 file.
    """

    if not text or not text.strip():
        raise ValueError("Script text cannot be empty.")

    output_folder = Path("output/audio")
    output_folder.mkdir(parents=True, exist_ok=True)

    safe_name = re.sub(
        r"[^a-zA-Z0-9_\-\u0900-\u097F]",
        "_",
        Path(filename).stem
    )

    if not safe_name:
        safe_name = "narration"

    output_file = output_folder / f"{safe_name}.mp3"

    chunks = split_text(text)

    with tempfile.TemporaryDirectory(
        dir=output_folder
    ) as temp_folder:

        temp_path = Path(temp_folder)
        chunk_files = []

        for index, chunk in enumerate(chunks):
            chunk_file = temp_path / f"chunk_{index:04d}.mp3"

            asyncio.run(
                generate_chunk(
                    chunk,
                    chunk_file,
                    voice,
                    rate,
                    pitch
                )
            )

            chunk_files.append(chunk_file)

        # Create FFmpeg concat file
        concat_file = temp_path / "files.txt"

        with concat_file.open(
            "w",
            encoding="utf-8"
        ) as file:
            for chunk_file in chunk_files:
                safe_path = chunk_file.resolve().as_posix()
                file.write(f"file '{safe_path}'\n")

        # Combine all audio chunks into one MP3
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-f", "concat",
                "-safe", "0",
                "-i", str(concat_file),
                "-c:a", "libmp3lame",
                "-b:a", "192k",
                str(output_file)
            ],
            capture_output=True,
            text=True,
            check=True
        )

    duration = get_audio_duration(output_file)

    return output_file, duration
