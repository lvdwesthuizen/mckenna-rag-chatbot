from pathlib import Path

import whisper


AUDIO_DIR = Path("./audio")
TRANSCRIPTS_DIR = Path("./transcripts")
SUPPORTED_EXTENSIONS = {".mp3", ".wav", ".m4a", ".flac", ".aac", ".ogg", ".mp4", ".webm"}


def main() -> None:
    TRANSCRIPTS_DIR.mkdir(parents=True, exist_ok=True)

    audio_files = sorted(
        file_path
        for file_path in AUDIO_DIR.iterdir()
        if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_EXTENSIONS
    )

    if not audio_files:
        print(f"No supported audio files found in {AUDIO_DIR.resolve()}")
        return

    model = whisper.load_model("small")

    for audio_file in audio_files:
        print(f"Transcribing {audio_file.name}...")
        result = model.transcribe(str(audio_file))

        output_file = TRANSCRIPTS_DIR / f"{audio_file.stem}.txt"
        with output_file.open("w", encoding="utf-8") as transcript_file:
            transcript_file.write(result["text"])

        print(f"Saved transcript to {output_file}")

    print(f"Transcription complete! Processed {len(audio_files)} file(s).")


if __name__ == "__main__":
    main()