from src.voice_generator import generate_voice

sample_text = """
कभी-कभी हम अपनी भावनाओं को समझ नहीं पाते।
हम दूसरों से प्यार करते हैं लेकिन खुद को भूल जाते हैं।
"""

audio_path, duration = generate_voice(
    text=sample_text,
    filename="subtitle_sync_test"
)

print("\nNEW HINDI VOICE GENERATED!")
print(f"Audio: {audio_path}")
print(f"Duration: {duration:.2f} seconds")