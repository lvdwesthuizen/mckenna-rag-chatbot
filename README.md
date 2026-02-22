# Terence McKenna Archive Chatbot

An AI-powered chatbot that lets you explore and ask questions about Terence McKenna's talks and ideas.

## Features

- 🔍 Semantic search across McKenna's audio archive transcripts
- 🤖 Natural language Q&A powered by AI
- 📚 References source material for every answer
- 🍄 Covers topics: psychedelics, consciousness, culture, time, language

## Technology Stack

- **Transcription**: OpenAI Whisper
- **Embeddings**: Sentence-Transformers (all-MiniLM-L6-v2)
- **Vector Database**: ChromaDB
- **LLM**: Ollama (Llama 3.1) or Gemini/Claude API
- **Interface**: Streamlit

## Setup Instructions

### Prerequisites

- Python 3.10+
- 8GB+ RAM
- Ollama installed (for local LLM)

### Installation

1. Clone this repository:

```bash
git clone https://github.com/YOUR-USERNAME/mckenna-chatbot.git
cd mckenna-chatbot
```

2. Create virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Download audio files:

```bash
python download_audio.py
```

5. Transcribe audio:

```bash
python transcribe_audio.py
```

6. Prepare data (embed and index):

```bash
python prepare_data.py
```

7. Run the chatbot:

```bash
streamlit run chatbot.py
```

## Project Structure

```
mckenna-chatbot/
├── download_audio.py      # Downloads from Internet Archive
├── transcribe_audio.py    # Transcribes audio with Whisper
├── prepare_data.py        # Creates embeddings and ChromaDB
├── chatbot.py            # Main Streamlit app
├── requirements.txt      # Python dependencies
├── .gitignore           # Files to exclude from Git
└── README.md            # This file
```

## Usage

1. Start the chatbot: `streamlit run chatbot.py`
2. Ask questions about McKenna's ideas
3. View source references for each answer

## Example Questions

- "What is the stoned ape theory?"
- "Explain McKenna's timewave zero theory"
- "What did Terence say about the nature of reality?"
- "How did he view language and culture?"

## Data Source

Audio archive: [Internet Archive - Terence McKenna Talks](https://archive.org/details/PsychedeliaRawArchivesOfTerenceMckennaTalks)

## License

This project is for educational purposes. Audio content belongs to the Terence McKenna estate.

## Acknowledgments

- Terence McKenna for the wisdom
- Internet Archive for preservation
- OpenAI for Whisper
- Anthropic/Google for LLM APIs
