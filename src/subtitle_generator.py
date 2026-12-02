
import asyncio
from pathlib import Path
import edge_tts

from src.voice_generator import (
    DEFAULT_VOICE,
    split_text
)


def format_timestamp(milliseconds):
    """Convert milliseconds into SRT timestamp format."""

    hours = milliseconds // 3600000
    milliseconds %= 3600000

    minutes = milliseconds // 60000
    milliseconds %= 60000

    seconds = milliseconds // 1000
    milliseconds %= 1000

    return (
        f"{hours:02}:"
        f"{minutes:02}:"
        f"{seconds:02},"
        f"{milliseconds:03}"
    )


async def generate_subtitle_chunks(
    text,
    output_file,
    voice=DEFAULT_VOICE,
    rate="+0%",
    pitch="+0Hz"
):
    """Generate subtitles using Edge TTS word boundaries."""

    chunks = split_text(text)

    subtitle_entries = []
    global_offset = 0
    subtitle_number = 1

    for chunk in chunks:

        communicate = edge_tts.Communicate(
            text=chunk,
            voice=voice,
            rate=rate,
            pitch=pitch,
            boundary="WordBoundary"
        )

        async for event in communicate.stream():

            if event["type"] == "WordBoundary":

                start = (
                    global_offset
                    + event["offset"] / 10000
                )

                end = (
                    start
                    + event["duration"] / 10000
                )

                word = event["text"]

                subtitle_entries.append(
                    (start, end, word)
                )

        # Obtain the duration of this chunk.
        audio_communicate = edge_tts.Communicate(
            text=chunk,
            voice=voice,
            rate=rate,
            pitch=pitch
        )

        audio_file = Path(output_file).parent / "temp_chunk.mp3"

        await audio_communicate.save(str(audio_file))

        from src.voice_generator import get_audio_duration

        chunk_duration = get_audio_duration(audio_file)

        global_offset += chunk_duration * 1000

        audio_file.unlink(missing_ok=True)

    # Group words into readable subtitle lines.
    grouped = []
    current_words = []
    group_start = None
    group_end = None

    for start, end, word in subtitle_entries:

        if group_start is None:
            group_start = start

        current_words.append(word)
        group_end = end

        text_line = " ".join(current_words)

        if (
            len(text_line) >= 38
            or end - group_start >= 3000
        ):
            grouped.append(
                (group_start, group_end, text_line)
            )

            current_words = []
            group_start = None

    if current_words:
        grouped.append(
            (
                group_start,
                group_end,
                " ".join(current_words)
            )
        )

    # Write SRT file.
    with open(
        output_file,
        "w",
        encoding="utf-8-sig"
    ) as file:

        for index, (start, end, text_line) in enumerate(
            grouped,
            start=1
        ):

            file.write(
                f"{index}\n"
                f"{format_timestamp(int(start))} --> "
                f"{format_timestamp(int(end))}\n"
                f"{text_line}\n\n"
            )

    print(f"Subtitles saved: {output_file}")
    print(f"Total subtitle entries: {len(grouped)}")


def generate_subtitles(
    text,
    output_file="output/subtitles/narration.srt",
    voice=DEFAULT_VOICE
):
    Path(output_file).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    asyncio.run(
        generate_subtitle_chunks(
            text,
            output_file,
            voice
        )
    )


if __name__ == "__main__":

    sample_text = """
    कभी-कभी हम अपनी भावनाओं को समझ नहीं पाते।
    हम दूसरों से प्यार करते हैं लेकिन खुद को भूल जाते हैं।
    """

    generate_subtitles(sample_text)

    print("SUBTITLE GENERATION COMPLETED!")
