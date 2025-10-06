# Architecture Overview

## System Architecture

The Voice AI Bicycle Shop Customer Support Bot is a simple, single-file implementation built on the Pipecat framework.

```mermaid
graph TB
    A[Browser Client] --> B[WebRTC Transport]
    B --> C[Deepgram STT]
    C --> D[OpenAI GPT-4]
    D --> E[OpenAI TTS]
    E --> B
    F[JSON Inventory] --> D
```

## Core Components

### 1. Single Bot File (`bot.py`)
- **WebRTC Transport**: Browser-based voice interactions via Pipecat
- **Deepgram STT**: Speech-to-text conversion
- **OpenAI GPT-4**: Natural language processing and conversation
- **OpenAI TTS**: Text-to-speech synthesis
- **JSON Inventory**: Simple file-based inventory lookup
- **Pipecat Pipeline**: Orchestrates the voice AI workflow

## Data Flow

1. **Input**: Customer speaks into browser microphone
2. **WebRTC**: Real-time audio streaming to bot
3. **STT**: Deepgram converts speech to text
4. **LLM**: OpenAI GPT-4 processes query with bicycle shop context
5. **Inventory**: Optional JSON file lookup for specific products
6. **TTS**: OpenAI TTS synthesizes response
7. **Output**: Customer hears response through browser speakers

## Deployment

### Local Development
```bash
uv run bot.py
# Opens on http://localhost:7860/client
```

### Docker
```bash
docker build -t bicycle-shop-bot .
docker run -p 7860:7860 --env-file .env bicycle-shop-bot
```

## Configuration

Simple environment variable configuration:
- `DEEPGRAM_API_KEY`: Speech-to-text service
- `OPENAI_API_KEY`: LLM and TTS service
- Optional: Shop name and bot configuration

## Security

- **Voice Data**: Temporary processing only, no storage
- **API Keys**: Environment variable management
- **WebRTC**: Secure browser-based communication