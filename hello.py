
"""Minimal Gradio example used to verify that the web UI is working."""

import gradio as gr


def greet(name):
    """Return a friendly greeting for the supplied name."""
    return "Hello " + name + "!"


# Connect the Python function to a text input and text output.
demo = gr.Interface(fn=greet, inputs="text", outputs="text")

# Start the demo on all network interfaces at port 5000.
demo.launch(server_name="0.0.0.0", server_port=5000)
