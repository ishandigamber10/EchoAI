from pathlib import Path
import torchaudio

from chatterbox.tts import ChatterboxTTS

print("=" * 50)
print("Loading Chatterbox...")
print("=" * 50)

model = ChatterboxTTS.from_pretrained(device="cuda")

print("✅ Model Loaded")

voice_path = "uploads/sample.wav"      # Replace with your test voice

text = "Hello, my name is Echo AI. This is the first successful voice clone."

print("Generating...")

wav = model.generate(
    text=text,
    audio_prompt_path=voice_path
)

output_dir = Path("outputs")
output_dir.mkdir(exist_ok=True)

output_path = output_dir / "test_output.wav"

torchaudio.save(
    str(output_path),
    wav.cpu(),
    model.sr
)

print(f"✅ Saved to {output_path}")