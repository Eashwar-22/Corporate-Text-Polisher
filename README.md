# The Passive-Aggressive Email Polisher

A web-based machine learning application that functions as a "tone transfer" tool. It accepts aggressive, informal, or frustrated input text and translates it into professional, diplomatic corporate language using a sequence-to-sequence transformer model.

## Core Functionality
- **Input**: Users type raw text (e.g., "This code is garbage").
- **Processing**: The model infers the intent and semantic meaning and regenerates the sentence.
- **Output**: The interface displays the polished version (e.g., "The current implementation has room for significant improvement").

## Technical Stack
- **Model**: T5-Small (Fine-tuned, Quantized)
- **Training**: Google Colab
- **Inference**: ONNX Runtime / CPU
- **Frontend**: Streamlit / Gradio
- **Hosting**: Hugging Face Spaces
