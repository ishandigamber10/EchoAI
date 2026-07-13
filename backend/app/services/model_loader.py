try:
    from chatterbox.tts import ChatterboxTTS
except ImportError:
    ChatterboxTTS = None
    print("WARNING: chatterbox-tts not installed. TTS functionality unavailable.")

import torch


class ModelLoader:

    _instance = None

    @classmethod
    def get_model(cls):

        if ChatterboxTTS is None:
            raise RuntimeError(
                "ChatterboxTTS is not installed. Install chatterbox-tts package to use TTS."
            )

        if cls._instance is None:

            device = "cuda" if torch.cuda.is_available() else "cpu"

            print(f"Loading Chatterbox on {device}...")

            cls._instance = ChatterboxTTS.from_pretrained(
                device=device
            )

            print("Model Ready!")

        return cls._instance
