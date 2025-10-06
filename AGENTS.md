# AGENTS.md

## Agent Role & Scope
This AGENTS.md guides the GitHub Copilot coding agent in this voice AI project built with Pipecat.  
The agent **may** propose pull requests (PRs) that add features, fix bugs, or refactor existing code, **but must not** modify sensitive configurations or core business policies without human review.

## Project Structure (for agent awareness)
- `bot.py` — single-file voice AI implementation with all components  
- `docs/` — architecture and project documentation  
- `data/` — optional JSON inventory file  
- `.env` — API keys and configuration  

The project uses a simplified single-file architecture. All voice AI logic is contained in `bot.py`.

## Coding & Style Conventions
- Use Python ≥ 3.10, type hints on all public APIs  
- Use snake_case for functions, PascalCase for classes  
- All modules must include docstrings (Google or NumPy style)  
- Error handling: adopt the `Result` or exception pattern consistently  
- For external API calls (STT, TTS, DB), always wrap in adapter classes and include retry/backoff  

## Testing & CI Requirements
- Every PR must include unit tests covering the new or changed logic (coverage ≥ 80% for new code)  
- Integration tests against stubbed STT / TTS or a mock Pipecat client  
- Run `pytest --cov` and `flake8` as part of CI  
- No PR may merge unless CI passes all tests, style checks, and type checks  

## Pull Request & Commit Guidelines
- Commit message prefix: `[voice-agent] <short summary>`  
- PR title should reflect the feature and module: e.g. `[flows] add refund_intent handler`  
- PR body should include:  
  1. Problem being solved  
  2. Summary of the change  
  3. How tested (unit, integration)  
  4. Rollout / backward compatibility notes (if any)  
- Changes should be limited to one logical concern per PR  

## Safety & Guardrails
- **Never** commit API keys or secrets  
- **Never** change infrastructure (e.g. Docker configs, Terraform) without direct human oversight  
- Major architectural refactors require a design doc and human approval  
- The agent should not guess or hallucinate domain logic — operations touching orders, payments, etc., must be backed by known policies or stub functions  

## Agentic Coding Instructions

- **Current Implementation**: Single-file `bot.py` using Pipecat framework for voice AI orchestration.
- **Speech Services**: Deepgram for speech-to-text, OpenAI TTS for text-to-speech synthesis.
- **Language Model**: OpenAI GPT-4 for natural language understanding and response generation.
- **Transport**: WebRTC via browser for real-time voice communication.
- **Inventory**: Optional JSON file (`data/inventory.json`) for product information.
- **Configuration**: All API keys and settings via environment variables in `.env` file.
- **Deployment**: Simple `uv run bot.py` command starts the voice assistant on `localhost:7860`.
- **Architecture**: Keep the single-file approach for simplicity unless complexity requires modularization.
- **Testing**: Focus on integration testing of the complete voice pipeline.
- **Documentation**: Update `docs/` when making significant changes to voice AI behavior.

## Local Overrides / Subdirectory Behavior
If an `AGENTS.md` is placed under a subdirectory (e.g. `flows/AGENTS.md`), it overrides or augments these instructions specifically for that directory’s context.

