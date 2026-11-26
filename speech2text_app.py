"""Simple Gradio application that transcribes an uploaded audio file."""

import gradio as gr
from transformers import pipeline


# Load Whisper when the application starts rather than on every request. This
# avoids repeatedly loading the model for each uploaded recording.
speech_to_text = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-tiny.en",
    chunk_length_s=30,
)


def transcript_audio(audio_file):
    """Transcribe the uploaded file and return only its recognized text."""
    if audio_file is None:
        return "Please upload an audio file."

    return speech_to_text(audio_file, batch_size=8)["text"]


# filepath gives the callback a local path that Transformers can read.
audio_input = gr.Audio(sources="upload", type="filepath", label="Audio file")
output_text = gr.Textbox(label="Transcript")

# Define the browser interface that connects the upload, callback, and output.
iface = gr.Interface(
    fn=transcript_audio,
    inputs=audio_input,
    outputs=output_text,
    title="Audio Transcription App",
    description="Upload an audio file to generate a transcript.",
)


# Start the local Gradio server when this script is run.
if __name__ == "__main__":
    iface.launch(server_name="0.0.0.0", server_port=5000)

