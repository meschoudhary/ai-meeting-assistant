# Build an AI Meeting Assistant: Instant Notes

In today's fast-paced work environments, brainstorming sessions, strategy
meetings, and problem-solving discussions generate valuable ideas and
decisions. However, manually capturing every detail is difficult. Important
follow-ups, deadlines, and action items can easily be missed.

This **AI-Powered Meeting Assistant** provides a practical solution. It uses
Whisper for speech recognition and a locally hosted Llama 3.2 model for
transcript correction, meeting-minute generation, and action-item extraction.
The result is a clearer, more structured record that helps teams stay aligned
without requiring someone to take notes throughout the meeting.

## What you will learn

- **Explore Whisper:** Convert recorded speech to text and understand the
  practical limits of automatic speech recognition.
- **Build a Gradio app:** Accept an uploaded audio file and display its
  transcript in a browser-based interface.
- **Create a complete speech-to-text workflow:** Use Whisper with supported
  audio files and return useful, readable output.
- **Use a local LLM:** Use IBM watsonx.ai concepts as a foundation for
  generative-AI workflows, while this implementation runs Llama 3.2 locally
  through Ollama.
- **Preprocess transcripts:** Remove unsupported characters and improve
  punctuation, spelling, grammar, and technical terminology.
- **Use PromptTemplate and chains:** Build LangChain workflows that generate
  meeting minutes, decisions, action items, assignees, and deadlines.
- **Integrate the components:** Combine Whisper, Gradio, Ollama, LangChain,
  and PyTorch into an end-to-end meeting assistant.

## Features

- Transcribes English meeting audio with openai/whisper-tiny.en.
- Corrects obvious transcription and formatting errors with Llama 3.2.
- Generates structured meeting minutes and action items.
- Creates a downloadable .txt file.
- Runs language-model processing locally through Ollama.
- Displays processing timings in the terminal for basic performance checks.

## Technology stack

- Python
- Hugging Face Transformers and Whisper
- PyTorch
- Ollama with Llama 3.2
- LangChain
- Gradio

## Requirements

- Python 3.10 or newer
- FFmpeg installed and available on your system PATH
- Ollama installed and running
- Enough memory to load Whisper and Llama 3.2

## Installation

### 1. Create and activate a virtual environment

~~~
python -m venv venv
~~~

Activate it:

~~~
# Windows PowerShell
venv\Scripts\Activate.ps1

# macOS/Linux
source venv/bin/activate
~~~

### 2. Install Python dependencies

~~~
python -m pip install -r requirements.txt
~~~

### 3. Install and prepare Ollama

Install Ollama from [ollama.com](https://ollama.com), then download the model:

~~~
ollama pull llama3.2
~~~

Make sure the Ollama service is running before starting the application.

### 4. Install FFmpeg

Install FFmpeg using your operating system's package manager or the official
FFmpeg distribution, and confirm that the ffmpeg command is available.

## Run the full meeting assistant

~~~
python speech_analyzer.py
~~~

Open the local Gradio URL shown in the terminal, upload an audio recording,
and wait for the generated minutes and task list. The app also provides a
download link for the generated text file.

## How the application works

1. Gradio receives the uploaded audio filepath.
2. Whisper transcribes the recording.
3. The transcript is normalized and passed to Llama 3.2.
4. Llama corrects obvious errors without intentionally inventing details.
5. A LangChain prompt asks Llama to produce meeting minutes and tasks.
6. The result is displayed and written to a temporary downloadable file.

## Other examples

This repository also contains smaller, focused examples:

| File | Purpose |
| --- | --- |
| speech2text_app.py | Basic Gradio speech-to-text application |
| simple_speech2text.py | Command-line Whisper transcription |
| simple_llm.py | Minimal LangChain and Ollama example |
| hello.py | Minimal Gradio installation test |

## Limitations

- The default Whisper model is English-only and relatively small.
- Accuracy depends on audio quality, accents, overlapping speakers, and
  background noise.
- The application does not perform speaker diarization.
- LLM-generated corrections and summaries should be reviewed before they are
  treated as an official record.
- Removing non-ASCII characters can alter accented names or words.

## Privacy

Whisper and Ollama run locally after their models have been downloaded. Audio
and transcripts should still be handled according to your organization's
privacy and retention policies. Do not process confidential recordings until
you have reviewed the behavior of every configured component.
