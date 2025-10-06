# 🚲 Voice AI Bicycle Shop Customer Support Bot

A sophisticated voice-powered AI customer support system built with Pipecat for bicycle shops. Handles customer inquiries, inventory checks, appointment booking, and general support through natural voice conversations.

## 🌟 Features

- **Natural Voice Conversations** - Powered by Deepgram STT and OpenAI TTS
- **Intelligent Responses** - Using OpenAI GPT-4 language model
- **Browser-Based Voice Interface** - WebRTC for real-time voice communication
- **Bicycle Shop Context** - AI assistant specialized for bike shop operations
- **Simple Architecture** - Single bot.py file, easy to understand and modify

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or later
- [uv](https://docs.astral.sh/uv/getting-started/installation/) package manager
- API keys for:
  - [Deepgram](https://console.deepgram.com/signup) (Speech-to-Text)
  - [OpenAI](https://auth.openai.com/create-account) (LLM and Text-to-Speech)

### Installation

1. **Clone and setup environment:**
   ```bash
   git clone <your-repo-url>
   cd voice-ai-customer-support-bot
   
   # Install dependencies
   uv sync
   ```

2. **Configure API keys:**
   ```bash
   cp env.example .env
   # Edit .env with your API keys
   ```

3. **Run the voice bot:**
   ```bash
   uv run bot.py
   ```

4. **Open http://localhost:7860** in your browser and click "Connect" to start talking!

## 📁 Project Structure

```
bot.py                  # Main voice AI bot (single file)
docs/                   # Documentation
data/                   # Inventory JSON file (optional)
.env                    # API keys and configuration
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file with:

```env
# AI Service API Keys (Required)
DEEPGRAM_API_KEY=your_deepgram_api_key
OPENAI_API_KEY=your_openai_api_key

# Shop Configuration (Optional)
BOT_NAME=Bicycle Shop Assistant
SHOP_NAME=Your Bicycle Shop
```

## 🧪 Testing

```bash
# Run tests
uv run pytest

# Run with coverage
uv run pytest --cov=src --cov-report=html
```

## � Deployment

### Local Development
```bash
uv run bot.py
```

### Docker
```bash
docker build -t bicycle-shop-bot .
docker run -p 7860:7860 --env-file .env bicycle-shop-bot
```



## 🛠️ Customization

### Customizing Voice and Responses

1. **Change TTS voice** - Edit `voice` parameter in `bot.py` (alloy, echo, fable, onyx, nova, shimmer)
2. **Modify system prompts** - Update the `system_prompt` variable in `bot.py`
3. **Add inventory data** - Create `data/inventory.json` with your bicycle inventory

## 🤝 Contributing

1. Follow the coding standards in `AGENTS.md`
2. Add tests for new features
3. Update documentation
4. Submit pull requests with clear descriptions

## 📄 License

Built with Pipecat framework. See individual licenses for dependencies.

## 🆘 Troubleshooting

### Common Issues

- **Audio not working**: Check browser permissions for microphone
- **API errors**: Verify API keys in `.env` file
- **Import errors**: Run `uv sync` to install dependencies
- **Connection issues**: Try different browser or check firewall

### Getting Help

- Check the [Pipecat documentation](https://docs.pipecat.ai/)
- Review `AGENTS.md` for development guidelines
- Open an issue with error details and logs