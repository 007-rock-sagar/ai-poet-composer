import base64
import os
import numpy as np
from openai import OpenAI
from scipy.io.wavfile import write as wav_write
from music21 import stream, note, scale


def generate_poem(api_key: str, provider: str, image_path: str | None, user_prompt: str, mood: str) -> str:
    if not api_key or not api_key.strip():
        raise ValueError("Please enter a valid API key.")

    if provider == "Google Gemini (Free Tier)":
        client = OpenAI(
            api_key=api_key.strip(),
             base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
            timeout=30.0
        )
        model_name = "gemini-3.5-flash-lite"
    else:
        client = OpenAI(api_key=api_key.strip(), timeout=30.0)
        model_name = "gpt-6-luna"

    prompt_text = f"Write a short, vivid 4-line poem in a {mood.lower()} tone."
    if user_prompt and user_prompt.strip():
        prompt_text += f" Theme: {user_prompt.strip()}"

    if image_path:
        with open(image_path, "rb") as f:
            b64_img = base64.b64encode(f.read()).decode("utf-8")
        content = [
            {"type": "text", "text": prompt_text},
            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64_img}"}}
        ]
    else:
        content = prompt_text

    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": "You are a creative poet and composer."},
            {"role": "user", "content": content}
        ]
    )
    return response.choices[0].message.content


def text_to_audio(text: str, mood: str, output_dir: str = "outputs") -> str:
    os.makedirs(output_dir, exist_ok=True)
    chosen_scale = scale.MajorScale("C") if mood == "Happy" else scale.MinorScale("A")

    words = text.split()
    melody = stream.Stream()

    for word in words[:16]:
        degree = (len(word) % 7) + 1
        pitch = chosen_scale.pitchFromDegree(degree)
        dur = min(max(len(word) * 0.25, 0.25), 1.5)
        melody.append(note.Note(pitch, quarterLength=dur))

    midi_path = os.path.join(output_dir, "soundtrack.mid")
    wav_path = os.path.join(output_dir, "soundtrack.wav")
    melody.write("midi", fp=midi_path)

    sample_rate = 44100
    bpm = 120.0
    sec_per_quarter = 60.0 / bpm
    audio_segments = []

    for n in melody.notes:
        freq = n.pitch.frequency
        duration_sec = float(n.quarterLength) * sec_per_quarter
        t = np.linspace(0, duration_sec, int(sample_rate * duration_sec), endpoint=False)

        wave = (
            0.6 * np.sin(2 * np.pi * freq * t)
            + 0.3 * np.sin(4 * np.pi * freq * t)
            + 0.1 * np.sin(6 * np.pi * freq * t)
        )

        fade_len = min(int(0.02 * sample_rate), len(t) // 4)
        if fade_len > 0:
            envelope = np.ones_like(t)
            envelope[:fade_len] = np.linspace(0, 1, fade_len)
            envelope[-fade_len:] = np.linspace(1, 0, fade_len)
            wave *= envelope

        audio_segments.append(wave)

    full_audio = np.concatenate(audio_segments) if audio_segments else np.zeros(sample_rate)
    full_audio = np.int16(full_audio / max(np.max(np.abs(full_audio)), 1e-6) * 32767 * 0.8)
    wav_write(wav_path, sample_rate, full_audio)

    return wav_path
