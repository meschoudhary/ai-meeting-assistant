"""Command-line Whisper example for transcribing one local audio file."""

import torch
from transformers import pipeline

# Build the Hugging Face automatic speech-recognition pipeline. Whisper Tiny
# English is relatively lightweight, making it suitable for a simple example.
# Audio is processed in 30-second chunks so longer recordings can be handled.
pipe = pipeline(
  "automatic-speech-recognition",
  model="openai/whisper-tiny.en",
  chunk_length_s=30,
)

# Replace this path with the audio file you want to transcribe.
sample = 'sample-meeting.wav'

# Transcribe the file. The returned dictionary contains the recognized text
# under the "text" key; batch_size controls how many chunks are processed
# together when the available hardware permits it.
prediction = pipe(sample, batch_size=8)["text"]

# Print the transcript for this command-line demonstration.
print(prediction)


















