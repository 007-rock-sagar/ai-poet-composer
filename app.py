import gradio as gr
from generate import generate_poem, text_to_audio


def run_pipeline(api_key, provider, image_path, user_prompt, mood):
    try:
        poem = generate_poem(api_key, provider, image_path, user_prompt, mood)
        audio_path = text_to_audio(poem, mood)
        return poem, audio_path
    except Exception as e:
        raise gr.Error(f"Generation failed: {str(e)}")


with gr.Blocks(title="AI Poet & Composer") as demo:
    gr.Markdown("# AI Poet & Composer\nGenerate a poem from a theme or image, paired with a matching procedural melody.")

    with gr.Row():
        with gr.Column():
            api_key_input = gr.Textbox(
                label="Enter API Key",
                type="password",
                placeholder="Paste your Gemini (AIza...) or OpenAI (sk-...) key"
            )
            provider_input = gr.Radio(
                choices=["Google Gemini (Free Tier)", "OpenAI"],
                value="Google Gemini (Free Tier)",
                label="API Provider"
            )
            image_input = gr.Image(
                type="filepath",
                label="Upload Inspiration Image (Optional)"
            )
            prompt_input = gr.Textbox(
                label="Poem Theme or Prompt",
                placeholder="e.g., Rain falling on an empty street at midnight"
            )
            mood_input = gr.Dropdown(
                choices=["Happy", "Melancholic", "Calm", "Mysterious"],
                value="Happy",
                label="Mood"
            )
            submit_btn = gr.Button("Generate Poem & Soundtrack", variant="primary")

        with gr.Column():
            poem_output = gr.Textbox(label="Generated Poem", lines=6)
            audio_output = gr.Audio(label="Generated Soundtrack", type="filepath")

    submit_btn.click(
        fn=run_pipeline,
        inputs=[api_key_input, provider_input, image_input, prompt_input, mood_input],
        outputs=[poem_output, audio_output]
    )

if __name__ == "__main__":
    demo.launch(inbrowser=True)
