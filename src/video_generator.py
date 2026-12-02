
from pathlib import Path
import subprocess

from moviepy import (
    ImageClip,
    AudioFileClip,
    concatenate_videoclips,
    concatenate_audioclips,
    CompositeAudioClip,
    vfx
)


class VideoGenerator:

    def __init__(self):
        self.width = 1920
        self.height = 1080
        self.fps = 24

        self.output_dir = Path("output/videos")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def create_video(
        self,
        images,
        audio_path,
        output_filename="final_video.mp4",
        subtitle_path=None,
        music_path=None
    ):

        if not images:
            raise ValueError("No images provided.")

        audio = AudioFileClip(str(audio_path))
        total_duration = audio.duration

        # Crossfade transition settings.
        transition_duration = 0.7

        # Calculate image duration while preserving total duration.
        image_duration = (
            total_duration +
            transition_duration * (len(images) - 1)
        ) / len(images)

        clips = []

        for index, image_path in enumerate(images):

            clip = (
                ImageClip(str(image_path))
                .with_duration(image_duration)
                .resized((self.width, self.height))
            )

            # Apply crossfade to every image except the first.
            if index > 0:
                clip = clip.with_effects([
                    vfx.CrossFadeIn(transition_duration)
                ])

            clips.append(clip)

        # Overlap clips to create smooth transitions.
        video = concatenate_videoclips(
            clips,
            method="compose",
            padding=-transition_duration
        )

        video = video.with_audio(audio)

        # Add optional background music.
        if music_path and Path(music_path).exists():

            music = AudioFileClip(str(music_path))

            # Loop music if it is shorter than the narration.
            if music.duration < total_duration:

                repetitions = int(
                    total_duration // music.duration
                ) + 1

                music = concatenate_audioclips(
                    [music] * repetitions
                )

            # Trim music to match narration duration.
            music = (
                music
                .subclipped(0, total_duration)
                .with_volume_scaled(0.12)
            )

            # Combine narration and background music.
            final_audio = CompositeAudioClip([
                audio,
                music
            ])

            video = video.with_audio(final_audio)

        # Export the base video first.
        output_path = self.output_dir / output_filename

        base_video_path = (
            self.output_dir / f"base_{output_filename}"
        )

        video.write_videofile(
            str(base_video_path),
            fps=self.fps,
            codec="libx264",
            audio_codec="aac",
            preset="medium",
            threads=4
        )

        # Burn Hindi subtitles into the video using FFmpeg.
        if subtitle_path and Path(subtitle_path).exists():

            subtitle_file = Path(subtitle_path).as_posix()

            subtitle_filter = (
                f"subtitles='{subtitle_file}':"
                "force_style='FontName=Noto Sans Devanagari,"
                "FontSize=38,"
                "PrimaryColour=&H00FFFFFF,"
                "OutlineColour=&H00000000,"
                "BorderStyle=1,"
                "Outline=2,"
                "Shadow=1,"
                "Alignment=2,"
                "MarginV=50'"
            )

            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-i", str(base_video_path),
                    "-vf", subtitle_filter,
                    "-c:v", "libx264",
                    "-preset", "medium",
                    "-crf", "20",
                    "-c:a", "copy",
                    str(output_path)
                ],
                check=True
            )

            base_video_path.unlink()

        else:
            base_video_path.replace(output_path)

        # Release resources.
        video.close()
        audio.close()

        if music_path and Path(music_path).exists():
            music.close()

        print("\nVIDEO GENERATED SUCCESSFULLY!")
        print(f"Video location: {output_path}")

        return output_path


if __name__ == "__main__":

    generator = VideoGenerator()

    images = [
        "output/images/section_1.jpg",
        "output/images/section_2.jpg",
        "output/images/section_3.jpg",
        "output/images/section_4.jpg",
        "output/images/section_5.jpg"
    ]

    audio_path = "output/audio/subtitle_sync_test.mp3"
    subtitle_path = "output/subtitles/narration.srt"
    music_path = "assets/music/background.mp3"

    generator.create_video(
        images=images,
        audio_path=audio_path,
        output_filename="crossfade_test.mp4",
        subtitle_path=subtitle_path,
        music_path=music_path
    )
