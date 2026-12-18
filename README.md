# AI Multimodal Poet & Composer 🎵

[![Live Demo on Hugging Face Spaces](https://shields.io🤗%20Hugging%20Face-Live%20Demo-yellow)](https://huggingface.co/spaces/ghost-decipher-007/AI-poet-composer)
[![Open in GitHub Codespaces](https://shields.io)](https://codespaces.new)

![Python](https://shields.io)
![Gradio](https://shields.io)
![Gemini](https://shields.io)
![License: MIT](https://shields.io)

A Bring-Your-Own-Key (BYOK) Gradio app combining multimodal LLM poetry generation (Gemini &amp; OpenAI) with procedural MIDI-to-WAV music synthesis.
Users can provide an inspiration image, a text prompt, or both to generate mood-based poetry paired with a custom, procedurally synthesized audio soundtrack.


 -->Key Features

• Bring Your Own Key (BYOK) Security: API keys are entered directly into a masked password field in the UI and held strictly in memory during execution—never hardcoded or stored on disk.
• Multi-Provider Support: Seamlessly switch between Google Gemini (via OpenAI API compatibility) and OpenAI models without changing code.
• Multimodal Vision & Text Input: Accepts optional image uploads alongside text themes to generate context-aware, 4-line poetry.
• Procedural Music Synthesis: Converts generated poetry into a 16-note MIDI melody using music21, mapping word lengths to scale degrees and durations in either C Major (Happy) or A Minor (Melancholic).
• In-Browser Audio Rendering: Automatically converts synthesized MIDI files into playable .wav audio tracks using fluidsynth.

--> Tech Stack

• Frontend UI: Gradio
• LLM Integration: OpenAI Python SDK (gemini-3.8-flash / gpt-6-luna)
• Symbolic Music & MIDI: music21
• Audio Synthesis: FluidSynth (FluidR3_GM.sf2)

--> Project Structure

ai-poet-composer/
├── app.py               # Gradio web interface, UI controls, and error handling
├── generator.py         # Multimodal LLM API logic and music21/FluidSynth pipeline
├── requirements.txt     # Python dependencies
├── packages.txt         # System-level Linux packages for cloud deployment
├── .gitignore           # Excludes generated audio files and cache directories
└── README.md            # Project documentation


--> Getting Started


Prerequisites

• Python 3.10 or higher
• A free API key from Google AI Studio (starts with AIza...) or an OpenAI API key (starts with sk-...).

Local Installation (Linux / WSL / macOS)

1. Clone the repository:bash
git clone https://github.com/007-rock-sagar/ai-poet-composer.git
cd ai-poet-composer
Use code with caution.
2. Install system audio dependencies:
	• Ubuntu / Debian / Colab:bash
sudo apt-get update && sudo apt-get install -y fluidsynth fluid-soundfont-gm
Use code with caution.
	• macOS (via Homebrew):bash
brew install fluid-synth
Use code with caution.
(Note: On macOS or Windows, update SOUNDFONT_PATH in generator.py to point to your local .sf2 SoundFont file.)
3. Install Python packages:bash
pip install -r requirements.txt
Use code with caution.
4. Launch the app:bash
python app.py
Use code with caution.
Open the local or public Gradio URL printed in your terminal.

 -->Running in Google Collab

1. Upload app.py, generator.py, and requirements.txt to your Colab session (or clone your GitHub repo).
2. Run the following commands in a Colab cell:bash
!apt-get -qq install -y fluidsynth fluid-soundfont-gm
!pip install -q -r requirements.txt
!python app.py
Use code with caution.
3. Click the generated *.gradio.live link to open the interactive web app.

--> How It Works

1. Input Encoding: If an image is uploaded, generator.py encodes it into Base64 and attaches it to the chat completion payload alongside the user's theme and selected mood.
2. Poem Generation: The LLM generates a 4-line poem tailored to the visual context and emotional tone.
3. Algorithmic Composition: The first 16 words of the poem are parsed:
	• Pitch: (len(word) % 7) + 1 selects a scale degree in C Major or A Minor.
	• Duration: len(word) * 0.25 (clamped between 0.25 and 1.5 quarter lengths) determines note rhythm.
4. Audio Rendering: music21 exports the stream to soundtrack.mid, and fluidsynth renders it into soundtrack.wav for immediate playback in Gradio.

--> Future Improvements

• [ ] Add support for multi-turn poem revisions using gr.ChatInterface.
• [ ] Allow users to select custom musical keys, instruments, and tempo (BPM).
• [ ] Map punctuation marks (commas, periods) to musical rests for natural phrasing.
• [ ] Add a one-click download button for the raw .mid file so users can import melodies into DAWs like GarageBand or FL Studio.

📄 License

This project is licensed under the MIT License — see the LICENSE file for details.
