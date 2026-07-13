from TTS.api import TTS

print("Loading XTTS model...")

tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

print("Model loaded!")

tts.tts_to_file(
    text="Hello, this is a test of the XTTS voice cloning system.",
    file_path="test.wav"
)

print("Generated test.wav")